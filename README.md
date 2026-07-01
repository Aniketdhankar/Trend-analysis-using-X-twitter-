## 🐦 Trend Analysis using X (Twitter) - Sentiment Analyzer

Analyze real-time sentiments around trending topics on **Twitter (X)** using OAuth2, AI-based NLP models, and a sleek web interface built with **Flask**.

### 📌 Features

* 🔐 **Twitter OAuth 2.0 Authorization**
* 🔍 **Real-time tweet fetching** using keywords
* 🤖 **Sentiment analysis** using Hugging Face Transformers
* 📊 **Visualizations** using Chart.js (Pie Chart + Table)
* 📄 **Downloadable CSV** with tweet sentiments
* 📥 **CSV upload** for reviewed TweetClaw, OpenClaw, and other tweet exports
* 🧼 Clean UI with responsive design


### 🚀 Technologies Used

| Layer     | Tools/Libraries                        |
| --------- | -------------------------------------- |
| Frontend  | HTML, CSS, Chart.js, PapaParse.js      |
| Backend   | Python (Flask), Tweepy, Requests       |
| NLP Model | Hugging Face `distilbert-base-uncased` |
| Auth      | Twitter API v2 (OAuth2 with PKCE)      |


### 🧰 Project Structure


├── app.py
├── templates/
│   ├── index.html
│   └── result.html
├── static/
│   └── 2.png (Background image)
├── README.md


### ⚙️ How to Run

#### 1. **Clone the Repository**

```bash
git clone https://github.com/Aniketdhankar/Trend-analysis-using-X-twitter-.git
cd Trend-analysis-using-X-twitter-
```

#### 2. **Add Your API Credentials**

Set these environment variables before using OAuth:

```bash
export TWITTER_CLIENT_ID="your-client-id"
export TWITTER_CLIENT_SECRET="your-client-secret"
export FLASK_SECRET_KEY="a-random-secret"
export TWITTER_REDIRECT_URI="http://127.0.0.1:5000/callback"
```

---

#### 3. **Install Required Packages**

Use the pinned project dependency list:

```bash
pip install -r requirements.txt
```

---

#### 4. **Run the App**

```bash
python app.py
```

Visit: `http://127.0.0.1:5000`

### 📥 CSV Uploads

The `/analyze_csv` route accepts CSV exports with any of these text columns:
`tweet`, `text`, `full_text`, `content`, `body`, or `message`. This makes the
app work with reviewed TweetClaw and OpenClaw exports without requiring a live
OAuth session for every batch.


### 🔒 Security Note

For real deployment:

* Store secrets in environment variables or `.env`
* Set `debug=False` in production

---

### 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.



### 📜 License

This project is licensed under the MIT License.
