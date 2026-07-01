import tweepy
import requests
from flask import Flask, redirect, request, session, url_for, render_template, jsonify
from requests.auth import HTTPBasicAuth
from urllib.parse import urlencode
from transformers import pipeline
import secrets
import hashlib
import base64
import os
from csv_sentiment import classify_texts, read_tweet_texts, summarize_rows, write_sentiment_rows

# Setup Flask App
app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", secrets.token_urlsafe(32))

# Twitter API Credentials
CLIENT_ID = os.environ.get("TWITTER_CLIENT_ID", "")
CLIENT_SECRET = os.environ.get("TWITTER_CLIENT_SECRET", "")
REDIRECT_URI = os.environ.get("TWITTER_REDIRECT_URI", "http://127.0.0.1:5000/callback")
AUTHORIZATION_URL = 'https://twitter.com/i/oauth2/authorize'
TOKEN_URL = 'https://api.twitter.com/2/oauth2/token'

# Load sentiment analysis model from Hugging Face
sentiment_analyzer = pipeline("sentiment-analysis")

def generate_code_verifier():
    return secrets.token_urlsafe(64)

def generate_code_challenge(code_verifier):
    sha256 = hashlib.sha256(code_verifier.encode('utf-8')).digest()
    return base64.urlsafe_b64encode(sha256).decode('utf-8').rstrip('=')

def require_twitter_config():
    missing = []
    if not CLIENT_ID:
        missing.append("TWITTER_CLIENT_ID")
    if not CLIENT_SECRET:
        missing.append("TWITTER_CLIENT_SECRET")
    if missing:
        return f"Set {', '.join(missing)} before using OAuth.", 400
    return None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/authorize', methods=['POST'])
def authorize():
    config_error = require_twitter_config()
    if config_error:
        return config_error
    topic = request.form.get('topic')
    tweet_count = int(request.form.get('tweet_count'))
    session['topic'] = topic
    session['tweet_count'] = tweet_count
    code_verifier = generate_code_verifier()
    session['code_verifier'] = code_verifier
    code_challenge = generate_code_challenge(code_verifier)
    params = {
        'response_type': 'code',
        'client_id': CLIENT_ID,
        'redirect_uri': REDIRECT_URI,
        'scope': 'tweet.read users.read offline.access',
        'state': 'random_state_string',
        'code_challenge': code_challenge,
        'code_challenge_method': 'S256'
    }
    auth_url = f"{AUTHORIZATION_URL}?{urlencode(params)}"
    return redirect(auth_url)

@app.route('/callback')
def callback():
    config_error = require_twitter_config()
    if config_error:
        return config_error
    auth_code = request.args.get('code')
    state = request.args.get('state')
    if not auth_code or not state:
        return "Error: Missing authorization code or state parameter", 400
    code_verifier = session.get('code_verifier')
    token_data = {
        'grant_type': 'authorization_code',
        'code': auth_code,
        'redirect_uri': REDIRECT_URI,
        'client_id': CLIENT_ID,
        'code_verifier': code_verifier
    }
    response = requests.post(TOKEN_URL, data=token_data, auth=HTTPBasicAuth(CLIENT_ID, CLIENT_SECRET))
    if response.status_code != 200:
        return f"Error: {response.status_code}, {response.text}"
    access_token = response.json()['access_token']
    session['access_token'] = access_token
    return redirect(url_for('fetch_tweets'))

@app.route('/fetch_tweets')
def fetch_tweets():
    topic = session.get('topic')
    tweet_count = session.get('tweet_count')
    if not topic or not tweet_count:
        return "Error: Missing topic or tweet count", 400
    if 'access_token' not in session:
        return redirect(url_for('index'))
    client = tweepy.Client(bearer_token=session['access_token'])
    tweets = client.search_recent_tweets(query=topic, max_results=tweet_count)
    tweet_texts = [tweet.text for tweet in tweets.data or []]
    rows = classify_texts(tweet_texts, sentiment_analyzer)
    sentiment_data = summarize_rows(rows)
    write_sentiment_rows('sentiment_analysis_results.csv', rows)
    return jsonify({
        'sentiment_data': sentiment_data,
        'positive_tweets': [row['tweet'] for row in rows if row['sentiment'] == 'positive'],
        'negative_tweets': [row['tweet'] for row in rows if row['sentiment'] == 'negative'],
        'neutral_tweets': [row['tweet'] for row in rows if row['sentiment'] == 'neutral']
    })

@app.route('/analyze_csv', methods=['POST'])
def analyze_csv():
    uploaded_file = request.files.get('tweet_csv')
    if uploaded_file is None or uploaded_file.filename == '':
        return "Upload a CSV file first.", 400
    try:
        tweet_texts = read_tweet_texts(uploaded_file)
    except ValueError as error:
        return str(error), 400
    rows = classify_texts(tweet_texts, sentiment_analyzer)
    write_sentiment_rows('sentiment_analysis_results.csv', rows)
    return jsonify({
        'sentiment_data': summarize_rows(rows),
        'rows': rows
    })

if __name__ == '__main__':
    app.run(debug=True)
