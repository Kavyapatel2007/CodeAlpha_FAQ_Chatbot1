# FAQ Chatbot (NLP + TF-IDF Cosine Similarity)

A simple chatbot that answers FAQs by matching a user's question to the most
similar stored question using NLTK preprocessing and TF-IDF cosine similarity.

## How it works
1. `faqs.json` stores question–answer pairs.
2. `app.py` preprocesses text (lowercase, remove punctuation, tokenize, remove
   stopwords, lemmatize) using NLTK.
3. All FAQ questions are converted into TF-IDF vectors with scikit-learn.
4. A user's question is vectorized the same way, and cosine similarity finds
   the closest matching FAQ.
5. The matching answer is returned via a Flask API and shown in a chat UI.

## Project structure
```
faq-chatbot/
├── app.py
├── faqs.json
├── requirements.txt
├── Procfile
├── templates/
│   └── index.html
└── static/
    ├── style.css
    └── script.js
```

## Run it locally
```bash
git clone https://github.com/YOUR_USERNAME/faq-chatbot.git
cd faq-chatbot
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Customize the FAQs
Edit `faqs.json` and add your own question/answer pairs in this format:
```json
{ "question": "Your question here?", "answer": "Your answer here." }
```
No code changes are needed — the app rebuilds the TF-IDF model automatically
on startup.

---

## Step-by-step: Publish to GitHub

1. Create a new repository on GitHub (e.g. `faq-chatbot`) — do NOT initialize
   it with a README (you already have one).
2. In your project folder, run:
```bash
git init
git add .
git commit -m "Initial commit: FAQ chatbot with NLP + TF-IDF matching"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/faq-chatbot.git
git push -u origin main
```
3. Refresh your GitHub page — your code is now live in the repo.

---

## Step-by-step: Deploy a live link (Render.com — free)

1. Go to https://render.com and sign up / log in (you can sign in with GitHub).
2. Click **New +** → **Web Service**.
3. Connect your GitHub account and select the `faq-chatbot` repository.
4. Fill in the settings:
   - **Name**: faq-chatbot (or any name)
   - **Runtime**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Instance Type**: Free
5. Click **Create Web Service**.
6. Render will install dependencies and deploy automatically. In a few
   minutes you'll get a live URL like:
   `https://faq-chatbot.onrender.com`
7. Open that link — your chatbot is now live for anyone to use.

Note: on the free tier the app may "sleep" after inactivity and take ~30–50
seconds to wake up on the next visit — this is normal.

---

## Step-by-step: Post it on LinkedIn

1. Take a screenshot or short screen recording of your chatbot answering a
   few questions in the browser.
2. Go to LinkedIn → **Start a post** → upload the image/video.
3. Use a post like this (edit freely):

```
🤖 Built a Python FAQ Chatbot using NLP!

I built an FAQ chatbot that uses NLTK for text preprocessing (tokenization,
stopword removal, lemmatization) and TF-IDF + cosine similarity to match
user questions to the most relevant answer — all wrapped in a simple Flask
web app with a clean chat interface.

🔧 Tech stack: Python, Flask, NLTK, scikit-learn
🔗 Live demo: https://faq-chatbot.onrender.com
💻 Code: https://github.com/YOUR_USERNAME/faq-chatbot

#Python #NLP #MachineLearning #Flask #Chatbot #Project
```
4. Add the GitHub and live demo links, then click **Post**.

---

## Tech summary (for your resume / portfolio)
- **NLP preprocessing**: NLTK (tokenization, stopword removal, lemmatization)
- **Matching technique**: TF-IDF vectorization + cosine similarity (scikit-learn)
- **Backend**: Flask REST API (`/chat` endpoint)
- **Frontend**: HTML/CSS/JavaScript chat interface
- **Deployment**: Render.com (Gunicorn WSGI server)
