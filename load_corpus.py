"""Load the BBC News corpus (SetFit/bbc-news on Hugging Face) and print basic stats."""
import pandas as pd
from datasets import load_dataset

# 1. Load both splits and merge them into one DataFrame (~2225 articles)
raw = load_dataset("SetFit/bbc-news")
ds = pd.concat(
    [raw["train"].to_pandas(), raw["test"].to_pandas()],
    ignore_index=True,
)

# 2. Light cleaning: drop empty texts and exact duplicates
ds = ds.dropna(subset=["text"])
ds = ds[ds["text"].str.strip() != ""]
ds = ds.drop_duplicates(subset="text").reset_index(drop=True)

# 3. The texts we will search / embed later
documents = ds["text"].tolist()

# 4. Quick statistics (whitespace tokens)
n_docs = len(documents)
n_tokens = sum(len(doc.split()) for doc in documents)

print(f"Loaded {n_docs} documents")
print(f"{n_docs} documents, {n_tokens} tokens, {n_tokens // n_docs} tokens/doc on average")

if __name__ == "__main__":
    # Extra info when you run this file directly
    print("\nArticles per topic:")
    print(ds["label_text"].value_counts().to_string())
