## 🐦 Trend Analysis using X (Twitter) — Sentiment Analyzer

Analyze real-time sentiments around trending topics on **Twitter (X)** using OAuth2, AI-based NLP models, and a sleek web interface built with **Flask**.

### 📌 Features

* 🔐 **Twitter OAuth 2.0 Authorization**
* 🔍 **Real-time tweet fetching** using keywords
* 🤖 **Sentiment analysis** using Hugging Face Transformers
* 📊 **Visualizations** using Chart.js (Pie Chart + Table)
* 📄 **Downloadable CSV** with tweet sentiments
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

Open `app.py` and replace the placeholders:

```python
CLIENT_ID = 'REPLACE_WITH_YOUR_TWITTER_CLIENT_ID'
CLIENT_SECRET = 'REPLACE_WITH_YOUR_TWITTER_CLIENT_SECRET'
app.secret_key = 'REPLACE_WITH_YOUR_SECRET_KEY'
```

---

#### 3. **Install Required Packages Manually**

You need the following Python libraries:

```bash
pip install flask
pip install tweepy
pip install requests
pip install transformers
pip install torch  # Required for transformers
```

> ✅ Optional: If you want to load `.env` files in the future, install `python-dotenv`:
>
> ```bash
> pip install python-dotenv
> ```

---

#### 4. **Run the App**

```bash
python app.py
```

Visit: [http://127.0.0.1:5000](http://127.0.0.1:5000)


### 🔒 Security Note

For real deployment:

* Store secrets in environment variables or `.env` (currently hardcoded)
* Set `debug=False` in production

---

### 🤝 Contributing

Pull requests are welcome. For major changes, please open an issue first to discuss what you'd like to change.



### 📜 License

This project is licensed under the MIT License.

