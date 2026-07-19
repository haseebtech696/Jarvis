import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from Head.Mouth import speak



# Download NLTK resources
def download_nltk():
    resources = {
        "punkt": "tokenizers/punkt",
        "punkt_tab": "tokenizers/punkt_tab",
        "stopwords": "corpora/stopwords"
    }

    for resource_name, resource_path in resources.items():
        try:
            nltk.data.find(resource_path)
        except LookupError:
            print(f"[INFO] Downloading {resource_name}...")
            nltk.download(resource_name)


download_nltk()



# Load Dataset

def load_dataset(file_path):
    dataset = []

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if "=" in line and not line.startswith("#"):
                question, answer = line.split("=", 1)

                dataset.append({
                    "question": question.strip().lower(),
                    "answer": answer.strip()
                })

    return dataset



# Preprocess Text

stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()


def preprocess_text(text):
    tokens = word_tokenize(text.lower())

    filtered = [
        stemmer.stem(word)
        for word in tokens
        if word.isalnum() and word not in stop_words
    ]

    return " ".join(filtered)



# Train TF-IDF

def train_tfidf_vectorizer(dataset):
    corpus = [preprocess_text(item["question"]) for item in dataset]

    vectorizer = TfidfVectorizer()

    X = vectorizer.fit_transform(corpus)

    return vectorizer, X



# Find Best Answer

def get_answer(question, vectorizer, X, dataset, threshold=0.35):
    processed = preprocess_text(question)

    question_vector = vectorizer.transform([processed])

    similarities = cosine_similarity(question_vector, X)

    best_index = similarities.argmax()

    score = similarities[0][best_index]

    print(f"Similarity Score : {score:.3f}")

    if score < threshold:
        return "Sorry, I don't know the answer to that yet."

    return dataset[best_index]["answer"]



# Initialize Brain
dataset_path = r"C:\Users\Smart Resource\OneDrive\Desktop\Jarvis\Jarvis\Data\Brain_Data\qna_data.txt"

print("[INFO] Loading brain...")

dataset = load_dataset(dataset_path)

print(f"[INFO] Loaded {len(dataset)} questions.")

print("[INFO] Training TF-IDF model...")

vectorizer, X = train_tfidf_vectorizer(dataset)

print("[INFO] Brain is ready!\n")



# Jarvis Mind

def mind(text):
    answer = get_answer(text, vectorizer, X, dataset)

    print("Jarvis:", answer)

    speak(answer)



# Test

if __name__ == "__main__":

    while True:
        user = input("You: ")

        if user.lower() in ["exit", "quit", "bye"]:
            speak("Goodbye!")
            print("Jarvis: Goodbye!")
            break

        mind(user)