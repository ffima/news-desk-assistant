"""TF-IDF baseline search. Usage: python baseline_search.py "your query" """
import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds

TOP_K = 5

if len(sys.argv) < 2:
    print('Usage: python baseline_search.py "your query"')
    sys.exit(1)

query = " ".join(sys.argv[1:])

# Fit TF-IDF on the corpus, then vectorise the query with the SAME vectoriser
vectorizer = TfidfVectorizer()
doc_matrix = vectorizer.fit_transform(documents)
query_vec = vectorizer.transform([query])

# Rank documents by cosine similarity
scores = cosine_similarity(query_vec, doc_matrix).ravel()
best = scores.argsort()[::-1][:TOP_K]

print(f'\nQuery: "{query}"')
for rank, i in enumerate(best, start=1):
    topic = ds.iloc[i]["label_text"]
    snippet = documents[i][:120].replace("\n", " ")
    print(f"{rank}. (score {scores[i]:.3f}) [{topic}] {snippet}...")
