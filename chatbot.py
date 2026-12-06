import json
import re
from pathlib import Path

import nltk
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class FAQChatbot:

    def __init__(self, data_file="faqs.json"):
        self.data_file = Path(__file__).resolve().parent / data_file
        self.stemmer = PorterStemmer()

        # Words that do not add much meaning
        self.stop_words = {
            "is", "am", "are", "the", "a", "an", "what",
            "who", "how", "why", "when", "where", "do",
            "does", "did", "can", "could", "would", "should",
            "of", "in", "on", "to", "for", "and", "or",
            "it", "this", "that", "with", "about", "me"
        }

        self.load_faqs()

    def load_faqs(self):
        """Load FAQ questions and answers from JSON."""

        with open(self.data_file, "r", encoding="utf-8") as file:
            data = json.load(file)

        self.faqs = data["faqs"]

        self.questions = [
            faq["question"] for faq in self.faqs
        ]

        # Convert questions into numerical vectors
        self.vectorizer = TfidfVectorizer(
            tokenizer=self.preprocess,
            token_pattern=None,
            lowercase=False
        )

        self.question_vectors = self.vectorizer.fit_transform(
            self.questions
        )

    def preprocess(self, text):
        """Clean and process user text using NLTK."""

        words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

        processed_words = []

        for word in words:
            if word not in self.stop_words:
                stemmed_word = self.stemmer.stem(word)
                processed_words.append(stemmed_word)

        return processed_words

    def get_response(self, user_question):
        """Find the closest FAQ and return its answer."""

        if not user_question.strip():
            return "Please enter a question."

        user_vector = self.vectorizer.transform(
            [user_question]
        )

        similarity_scores = cosine_similarity(
            user_vector,
            self.question_vectors
        )

        best_match_index = similarity_scores.argmax()
        best_score = similarity_scores[0][best_match_index]

        # Minimum similarity threshold
        if best_score < 0.20:
            return (
                "Sorry, I couldn't find a suitable answer. "
                "Please try asking another question."
            )

        return self.faqs[best_match_index]["answer"]


# Run a simple chatbot test
if __name__ == "__main__":

    bot = FAQChatbot()

    print("\n===== FAQ CHATBOT =====")
    print("Type 'exit' to stop the chatbot.")

    while True:
        question = input("\nYou: ")

        if question.lower().strip() == "exit":
            print("Chatbot: Thank you for using our FAQ chatbot!")
            break

        answer = bot.get_response(question)

        print("Chatbot:", answer)