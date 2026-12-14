# Physics papers RAG chatbot: evaluation

Four open-access arXiv papers (topological insulators, quantum spin liquids, time-crystalline order, anyons), 126 pages, split into 587 to 607 chunks. A chatbot answers from them with the paper and page shown. Two kinds of check:

1. **Notebook** (`physics_rag_eval.ipynb`, Google Colab, needs your own Gemini key as the Colab secret `GOOGLE_API_KEY`): 20 auto-generated questions, answered three ways, graded by an LLM.
2. **Retrieval check** (no LLM, no key): [ragcheck](https://github.com/yogo8347/rag-evaluations) measures whether the retriever finds the right passage and whether it can tell when the answer is missing.

## Notebook result (20 questions, one run)

| Setup | Correct | Wrong or invented | Said "I don't know" |
|---|---|---|---|
| Model alone, forced to answer | 12 | 8 | 0 |
| Chatbot, 5 chunks | 19 | 0 | 1 |
| Chatbot, 8 chunks | 19 | 0 | 1 |

Limits: only 20 questions, so 5 versus 8 chunks differ by at most one question. Questions are generated from the same chunks the chatbot searches and the grader is the same model family, so treat it as a sanity check, not a benchmark. The baseline was forced to answer, unlike the meeting test.

## Retrieval check (ragcheck)

```bash
pip install pypdf "git+https://github.com/yogo8347/rag-evaluations"
python fetch.py corpora/physics            # downloads the papers and extracts text; nothing is stored in this repo
ragcheck run corpora/physics questions.jsonl
```

`questions.jsonl`: 30 answerable questions (an evidence phrase from the text) and 10 unanswerable ones.

| Retriever | hit@1 | hit@3 | hit@5 | hit@8 | MRR | Refuses unanswerable (88% to 90% of answerable kept) |
|---|---|---|---|---|---|---|
| BM25, 1250 characters | 0.70 | 0.97 | 1.00 | 1.00 | 0.83 | 70% (AUROC 0.90) |

* Clean written text is easy to search: the evidence is in the top 3 chunks for 97% of questions. This agrees with the notebook, where 5 and 8 chunks both gave 19 of 20 correct.
* Chunk size from 400 to 2000 characters changes hit@5 only from 0.93 to 1.00, inside the noise.
* A similarity cut-off alone still lets about 30% of unanswerable questions through.
* Limits: questions written by one author after reading sampled passages (wording close to the text, which favours keyword search); embedding and hybrid retrieval were deliberately not run on this corpus; only 4 papers.


The meeting-transcript chatbot is a separate project: [meeting-assistant](https://github.com/yogo8347/meeting-assistant).
