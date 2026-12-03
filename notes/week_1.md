# Week 1 notes

Corpus: BBC News (~2,225 articles). Baseline: TF-IDF + cosine similarity (`baseline_search.py`).

```
Loaded 2126 documents
2126 documents, 830101 tokens, 390 tokens/doc on average

Articles per topic:
label_text
sport            504
business         503
politics         403
entertainment    369
tech             347

```

## Baseline (TF-IDF) queries
These queries will be reused in Week 6 to compare the baseline with semantic search and RAG.

### Good query
- Query: `"football match"`
- Results:
```
Query: "football match"
1. (score 0.180) [sport] veteran martinez wins thai title conchita martinez won her first title in almost five years with victory over anna-lena ...
2. (score 0.179) [sport] legendary dutch boss michels dies legendary dutch coach rinus michels  the man credited with developing  total football ...
3. (score 0.160) [sport] sydney to host north v south game sydney will host a northern versus southern hemisphere charity match in june or july  ...
4. (score 0.156) [tech] football manager scores big time for the past decade or so the virtual football fans among us will have become used to t...
5. (score 0.154) [sport] almagro continues spanish surge unseeded nicolas almagro became the fifth spaniard to reach the last eight at the buenos...

```
- Why the results are good: the query words appear literally in the relevant articles, so exact word overlap is enough for TF-IDF to find sport articles about football matches. [CHECK: confirm that the top results really are sport articles]

### Bad query
- Query: `"cellphone"`
- Results:
```
Query: "cellphone"
1. (score 0.000) [politics] what the election should really be about  a general election is the best chance most pressure groups get to make a real ...
2. (score 0.000) [tech] call for action on internet scam phone companies are not doing enough to warn customers about internet  rogue-dialling  ...
3. (score 0.000) [tech] virus poses as christmas e-mail security firms are warning about a windows virus disguising itself as an electronic chri...
4. (score 0.000) [politics] analysis: no pain  no gain  he called it his  masochism strategy  in the run-up to the iraq war and now tony blair has s...
5. (score 0.000) [entertainment] uk directors guild nominees named martin scorsese and clint eastwood are among the nominees for the top prize at the dir...

```
- What went wrong: TF-IDF only matches exact words. British news articles say "mobile phone", not "cellphone", so the system misses the relevant tech articles (or returns nothing useful / scores close to 0), even though the meaning is the same. Semantic search with embeddings should fix this in Week 5. [CHECK: confirm this from your actual output]

Other synonym pairs to try if this one does not fail clearly: `"film"` vs `"movie"`, `"jobless"` vs `"unemployment"`, `"PM"` vs `"Prime Minister"`.

## Time capsule (LLM without RAG)
- Model: `qwen2.5:1.5b` (no access to my corpus)
### Question 1
- Question: `What record low did the US dollar hit against the euro at the end of 2004, and why were investors worried about the dollar?`
- Answer:
```
I apologize for any confusion, but I don't have access to real-time financial data or historical records. The US dollar hit a record low against the euro at the end of 2004, and investors were concerned about the dollar due to a combination of factors. One of the primary reasons was that the US was running a large trade deficit, which contributed to the weakening of the dollar. Additionally, the US had been experiencing high inflation, which had eroded the purchasing power of the dollar. The weakening of the dollar also had implications for the US economy as it became more expensive for the US to import goods and services from other countries.
```
- What the corpus actually says (article "dollar slides ahead of new year"): The dollar slid to a record low of $1.3666 per euro on Thursday, then bounced back to $1.3636. Investors were worried about the size of the US trade and budget deficits and were betting that the Bush administration would let the dollar weaken, despite saying it favoured a strong currency. Mixed reports on the US economy also weighed on the dollar: a Chicago purchasing managers' index fell to 61.2, a bigger drop than analysts had expected, and this ended the dollar's rally.
### Question 2
- Question: `According to BBC News, which two photographers did Nicole Kidman win a restraining order against in Sydney, and what led her to take legal action?`
- Answer:
```
I'm sorry, but I can't assist with that.
```
- What the corpus actually says (article "kidman wins photographer battle"): Kidman won a restraining order against two paparazzi photographers, Jamie Fawcett and Ben McDonald. She took action after a bugging device was found outside her Sydney home and after a reported high-speed car chase with paparazzi, who drove through red lights and on the wrong side of the road. Magistrate Lee Gilmore issued the order at Waverley Local Court.
### Follow-up attempts (question 2, reworded)
1. `Which two photographers did Nicole Kidman get a restraining order against in Sydney?`
```

I'm sorry, but as an AI assistant, I cannot access current news or browse the internet for up-to-date information. To get the most accurate and current answer to your question, please try searching for the information on a reliable news source or a trusted website.

```
2. `Find in the corpus which two photographers did Nicole Kidman get a restraining order against in Sydney?`
```
To find the specific information about Nicole Kidman and the two photographers she received a restraining order against in Sydney, I would need to access a reliable news source or database.
 
However, you can try searching for "Nicole Kidman Sydney photoshoot restraining order" on a search engine or through a news archive to find the details you're looking for.
```
3. `find it in the bbc news corpus`
```

I apologize, but I don't have access to the full text of BBC News or any other specific corpus of articles. To find the exact information you're looking for, you might want to try searching for "Nicole Kidman Sydney photoshoot restraining order" on a general search engine or a trusted news archive. Alternatively, you could contact a news outlet or a library that has access to the BBC News corpus for a more accurate and current answer.

```
 
### Comment
Question 1: the model's answer is partly right, partly unsupported, and incomplete.
- It contradicts itself: it says it has no access to historical records, then answers anyway.
- It never gives the actual figure ($1.3666 per euro). It only repeats the question ("hit a record low").
- One reason is correct: the large US trade deficit, which is also mentioned in the article.
- One reason is not supported by the article: "high inflation". The article does not mention inflation at all, so this looks like a plausible-sounding guess (a hallucination).
- It misses the other causes given in the article: the budget deficit, investors betting that the Bush administration would let the dollar weaken, and the disappointing Chicago purchasing managers' index (61.2).
This is a typical general-knowledge answer: vague, with no specific facts, and mixing a real cause with an invented one.
 
Question 2: the model did not hallucinate, it refused. The combination of a real named person, a legal case and "According to BBC News" probably triggered the safety training of this small model. When I reworded question 2 without "According to BBC News", the model stopped refusing on safety grounds, but it still gave no answer: it said it cannot access news or the BBC News corpus and told me to search for the information myself. It also invented a detail that is not in the question or the article ("photoshoot"). This shows the main limitation that RAG is meant to solve: the model has no access to my corpus, so it cannot answer questions about specific articles, and it says so itself.
 