# News Desk Assistant

An NLP assistant for a corpus of BBC news articles that classifies articles by topic, extracts people, places and organisations, summarises articles, and lets users search past articles by meaning.

## Corpus
- Source: BBC News dataset (Greene & Cunningham, 2006), via Hugging Face: [SetFit/bbc-news](https://huggingface.co/datasets/SetFit/bbc-news)
- Size: ~2,225 documents (full news articles), 5 topics: business, entertainment, politics, sport, tech
- Why I chose it: The articles are full-length English news texts rich in named entities, which makes them well suited to entity extraction, summarisation and search. The corpus also comes with topic labels, so I can train and evaluate a topic classifier without annotating anything myself.

## Setup
```bash
git clone https://github.com/YOU/news-desk-assistant.git
cd news-desk-assistant
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

Local LLM: install [Ollama](https://ollama.com/download), then:
```bash
ollama pull qwen2.5:1.5b
```

Run:
```bash
python load_corpus.py                      # load the corpus and print statistics
python baseline_search.py "your query"     # TF-IDF baseline search (top 5 results)
python llm_check.py                        # check that the local LLM answers from Python
```

## Week 1 Progress
This week I set up the project repository with a virtual environment, a `.gitignore` and a `requirements.txt`, and installed Ollama with the `qwen2.5:1.5b` model, which I can now call from a Python script. I chose the BBC News corpus (~2,225 articles across five topics) because its full-length articles are rich in named entities and its topic labels will let me evaluate classification later. I wrote `load_corpus.py`, which merges the train and test splits, removes empty and duplicate texts and prints basic statistics, and `baseline_search.py`, a TF-IDF search engine that ranks articles by cosine similarity to a query. One issue I encountered is that the Hugging Face dataset card does not specify a licence and states that all rights to the articles belong to the BBC, so I am using the corpus strictly for non-commercial academic purposes. [ВСТАВЬ: or replace with a real problem you hit — an error message, an installation issue — the instructions ask for a real one.]
