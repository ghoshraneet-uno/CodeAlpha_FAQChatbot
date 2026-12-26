# ==========================================
# CODEALPHA FAQ CHATBOT
# NLP AND MACHINE LEARNING ENGINE
# ==========================================

import re
import nltk

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from faq_data import faqs


# ==========================================
# DOWNLOAD NLTK RESOURCES
# ==========================================

def download_nltk_resources():

    resources = [
        ("tokenizers/punkt", "punkt"),
        ("tokenizers/punkt_tab", "punkt_tab"),
        ("corpora/stopwords", "stopwords")
    ]

    for resource_path, package in resources:

        try:
            nltk.data.find(resource_path)

        except LookupError:
            nltk.download(package, quiet=True)


download_nltk_resources()


# ==========================================
# TEXT PREPROCESSING
# ==========================================

stop_words = set(stopwords.words("english"))


def preprocess_text(text):

    text = text.lower()

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    tokens = word_tokenize(text)

    tokens = [
        word for word in tokens
        if word not in stop_words
    ]

    return " ".join(tokens)


# ==========================================
# PREPARE FAQ DATA
# ==========================================

questions = []
faq_indices = []

for index, faq in enumerate(faqs):

    all_questions = [
        faq["question"]
    ] + faq["variations"]

    for question in all_questions:

        questions.append(preprocess_text(question))

        faq_indices.append(index)


# ==========================================
# TF-IDF VECTORIZATION
# ==========================================

vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    sublinear_tf=True
)

faq_vectors = vectorizer.fit_transform(questions)


# ==========================================
# CHATBOT RESPONSE FUNCTION
# ==========================================

def get_response(user_question, category="Both"):

    if not user_question.strip():

        return {
            "answer": "Please enter a question.",
            "confidence": 0,
            "category": "None",
            "matched_question": None
        }

    processed_question = preprocess_text(user_question)

    if not processed_question:

        return {
            "answer": "Please enter a meaningful question.",
            "confidence": 0,
            "category": "None",
            "matched_question": None
        }

    user_vector = vectorizer.transform(
        [processed_question]
    )

    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    ).flatten()

    # Find the best FAQ match

    best_match = None
    best_score = 0

    for position, score in enumerate(similarity_scores):

        faq_index = faq_indices[position]

        faq = faqs[faq_index]

        # Category filtering

        if category != "Both" and faq["category"] != category:
            continue

        if score > best_score:

            best_score = score
            best_match = faq

    # Confidence threshold

    threshold = 0.20

    if best_match is None or best_score < threshold:

        return {
            "answer": (
                "I'm sorry, I couldn't find a suitable answer. "
                "Please try asking your question differently."
            ),
            "confidence": round(best_score * 100, 2),
            "category": "Unknown",
            "matched_question": None
        }

    return {
        "answer": best_match["answer"],
        "confidence": round(best_score * 100, 2),
        "category": best_match["category"],
        "matched_question": best_match["question"]
    }