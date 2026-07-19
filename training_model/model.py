import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity



# Download NLTK Resources

def download_nltk():
    resources = {
        "punkt": "tokenizers/punkt",
        "punkt_tab": "tokenizers/punkt_tab",
        "stopwords": "corpora/stopwords",
    }

    for name, path in resources.items():
        try:
            nltk.data.find(path)
        except LookupError:
            print(f"[INFO] Downloading {name}...")
            nltk.download(name)


download_nltk()



# Load Dataset

def load_dataset(file_path):
    dataset = []

    with open(file_path, "r", encoding="utf-8", errors="replace") as file:
        for line in file:

            line = line.strip()

            if not line:
                continue

            if line.startswith("#"):
                continue

            if "=" not in line:
                continue

            question, answer = line.split("=", 1)

            dataset.append(
                {
                    "question": question.strip().lower(),
                    "answer": answer.strip(),
                }
            )

    return dataset



# Preprocess

stop_words = set(stopwords.words("english"))
stemmer = PorterStemmer()


def preprocess_text(text):

    tokens = word_tokenize(text.lower())

    tokens = [
        stemmer.stem(word)
        for word in tokens
        if word.isalnum() and word not in stop_words
    ]

    return " ".join(tokens)



# Train TF-IDF

def train_tfidf_vectorizer(dataset):

    corpus = []

    for item in dataset:
        corpus.append(preprocess_text(item["question"]))

    vectorizer = TfidfVectorizer()

    X = vectorizer.fit_transform(corpus)

    return vectorizer, X



# Find Best Match

def get_answer(question, vectorizer, X, dataset, threshold=0.6, min_known_ratio=0.5):

    processed_question = preprocess_text(question)
    tokens = processed_question.split()

    # ---- Out-of-vocabulary check ----

    vocab = vectorizer.vocabulary_
    known_tokens = [t for t in tokens if t in vocab]

    known_ratio = (len(known_tokens) / len(tokens)) if tokens else 0.0

    if tokens and known_ratio < min_known_ratio:
        print(f"Known word ratio  : {known_ratio:.2f} (too many unknown words)")
        return None

    # ---- Similarity check ----
    question_vector = vectorizer.transform([processed_question])

    similarities = cosine_similarity(question_vector, X)

    best_index = similarities.argmax()

    similarity = similarities[0][best_index]

    matched_question = dataset[best_index]["question"]

    print(f"Similarity Score : {similarity:.3f}")
    print(f"Matched Question : {matched_question}")

    if similarity < threshold:
        return None

    return dataset[best_index]["answer"]



# Initialize Brain

dataset_path = (
    r"C:\Users\Smart Resource\OneDrive\Desktop\Jarvis"
    r"\Jarvis\Data\Brain_Data\qna_data.txt"
)

print("[INFO] Loading brain...")

dataset = load_dataset(dataset_path)

print(f"[INFO] Loaded {len(dataset)} questions.")

print("[INFO] Training TF-IDF model...")

vectorizer, X = train_tfidf_vectorizer(dataset)

print("[INFO] Brain is ready!\n")



# Public Function

def mind(text):
    """
    Returns answer if found.
    Returns None if no answer exists.
    """

    return get_answer(
        text,          # positional -> fills "question" parameter
        vectorizer,
        X,
        dataset,
    )