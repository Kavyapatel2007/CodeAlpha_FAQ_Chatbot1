import json
import re
import string

import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from flask import Flask, render_template, request, jsonify
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ---------- One-time NLTK downloads ----------
_NLTK_RESOURCES = {
    "punkt": "tokenizers/punkt",
    "punkt_tab": "tokenizers/punkt_tab",
    "stopwords": "corpora/stopwords",
    "wordnet": "corpora/wordnet",
    "omw-1.4": "corpora/omw-1.4",
}
for pkg, resource_path in _NLTK_RESOURCES.items():
    try:
        nltk.data.find(resource_path)
    except LookupError:
        nltk.download(pkg, quiet=True)

app = Flask(__name__)

lemmatizer = WordNetLemmatizer()
STOPWORDS = set(stopwords.words("english"))


# ---------- Load FAQs ----------
with open("faqs.json", "r", encoding="utf-8") as f:
    FAQS = json.load(f)

QUESTIONS = [item["question"] for item in FAQS]
ANSWERS = [item["answer"] for item in FAQS]


# ---------- Preprocessing ----------
def preprocess(text: str) -> str:
    """Lowercase, remove punctuation, tokenize, remove stopwords, lemmatize."""
    text = text.lower()
    text = re.sub(f"[{re.escape(string.punctuation)}]", " ", text)
    tokens = nltk.word_tokenize(text)
    tokens = [
        lemmatizer.lemmatize(tok)
        for tok in tokens
        if tok not in STOPWORDS and tok.strip() != ""
    ]
    return " ".join(tokens)


# ---------- Build TF-IDF matrix over preprocessed FAQ questions ----------
PROCESSED_QUESTIONS = [preprocess(q) for q in QUESTIONS]
vectorizer = TfidfVectorizer()
FAQ_VECTORS = vectorizer.fit_transform(PROCESSED_QUESTIONS)

CONFIDENCE_THRESHOLD = 0.25  # below this we say "I don't know"


def get_best_match(user_question: str):
    processed = preprocess(user_question)
    if processed.strip() == "":
        return None, 0.0

    user_vector = vectorizer.transform([processed])
    similarities = cosine_similarity(user_vector, FAQ_VECTORS)[0]

    best_idx = similarities.argmax()
    best_score = float(similarities[best_idx])

    if best_score < CONFIDENCE_THRESHOLD:
        return None, best_score

    return ANSWERS[best_idx], best_score


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(force=True)
    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"answer": "Please type a question.", "confidence": 0})

    answer, score = get_best_match(user_message)

    if answer is None:
        answer = "Sorry, I don't have an answer for that. Try rephrasing your question."

    return jsonify({"answer": answer, "confidence": round(score, 2)})


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(debug=False, host="0.0.0.0", port=port)
