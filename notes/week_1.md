# Week 1 notes

Corpus: BBC News (~2,225 articles). Baseline: TF-IDF + cosine similarity (`baseline_search.py`).

[ВСТАВЬ: output of `python load_corpus.py`]

## Baseline (TF-IDF) queries
These queries will be reused in Week 6 to compare the baseline with semantic search and RAG.

### Good query
- Query: `"football match"`
- Results:
```
[ВСТАВЬ: output of python baseline_search.py "football match"]
```
- Why the results are good: the query words appear literally in the relevant articles, so exact word overlap is enough for TF-IDF to find sport articles about football matches. [CHECK: confirm that the top results really are sport articles]

### Bad query
- Query: `"cellphone"`
- Results:
```
[ВСТАВЬ: output of python baseline_search.py "cellphone"]
```
- What went wrong: TF-IDF only matches exact words. British news articles say "mobile phone", not "cellphone", so the system misses the relevant tech articles (or returns nothing useful / scores close to 0), even though the meaning is the same. Semantic search with embeddings should fix this in Week 5. [CHECK: confirm this from your actual output]

Other synonym pairs to try if this one does not fail clearly: `"film"` vs `"movie"`, `"jobless"` vs `"unemployment"`, `"PM"` vs `"Prime Minister"`.

## Time capsule (LLM without RAG)
- Model: `qwen2.5:1.5b` (no access to my corpus)
- Question: [ВСТАВЬ: a specific question about one article in your corpus, e.g. "According to BBC News, what did [company/person from an article] announce in 2004?"]
- Answer:
```
[ВСТАВЬ: the model's exact answer, copied from the terminal]
```
- What the corpus actually says: [ВСТАВЬ: the correct answer, from the article]
- My comment: [ВСТАВЬ: is the answer vague, wrong, or hallucinated?]

In Week 5, RAG will answer the same question using retrieved articles from the corpus, and I will compare the two answers.
