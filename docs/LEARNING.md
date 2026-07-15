# Learning roadmap and reading list

The reading is assigned **per phase**, right before the phase that uses it — reading about
embeddings is 10× more useful the week you're implementing them.

## How to read a paper (if it's your first few)

Three passes (from S. Keshav's classic "How to Read a Paper"):
1. Title, abstract, intro, section headings, conclusion — 5 minutes. Decide if it matters to you.
2. Read fully but skip proofs/math details; look hard at figures and tables — ~1 hour.
3. (Only for core papers) Re-read trying to mentally re-implement it.

For this project, pass 2 is enough for everything except Sentence-BERT, which deserves pass 3.

---

## Phase 2 — Classical NLP (TF-IDF)

- **Manning, Raghavan, Schütze — *Introduction to Information Retrieval*, Chapter 6**
  (free: https://nlp.stanford.edu/IR-book/) — term weighting, TF-IDF, the vector space model,
  cosine similarity. The single most useful chapter for this phase.
- Salton & Buckley (1988), "Term-weighting approaches in automatic text retrieval" — the
  historical source; skim to see how old and durable the idea is.

**After this phase you should be able to explain:** why raw word counts are bad, what IDF fixes,
why cosine instead of Euclidean distance, and why TF-IDF can't see synonyms.

## Phase 3 — Embeddings

- **Reimers & Gurevych (2019), "Sentence-BERT: Sentence Embeddings using Siamese BERT-Networks"**
  — arXiv:1908.10084. **The core paper of this project.** Why plain BERT is terrible for
  similarity search (Table 1!) and how the siamese structure + pooling fixes it.
- Muennighoff et al. (2022), "MTEB: Massive Text Embedding Benchmark" — arXiv:2210.07316.
  How embedding models are compared; where our model choices come from
  (leaderboard: https://huggingface.co/spaces/mteb/leaderboard).
- Background only if BERT/transformers are unfamiliar: Vaswani et al. (2017) "Attention Is All
  You Need" (arXiv:1706.03762); Devlin et al. (2018) "BERT" (arXiv:1810.04805). Jay Alammar's
  "The Illustrated Transformer" is a gentler start than either.

**After this phase you should be able to explain:** what a vector embedding is, why cosine
similarity in embedding space captures meaning, the bi-encoder vs cross-encoder trade-off, and
why we chunk long documents.

## Phase 4 — LLM-as-judge

- **Zheng et al. (2023), "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"** —
  arXiv:2306.05685. The paper that named the technique; read especially the biases section
  (position bias, verbosity bias, self-enhancement bias) — we must mitigate all of these.

**After this phase you should be able to explain:** why LLM judges are inconsistent and how
rubrics + structured output + temperature 0 help, which biases survive those mitigations, and
when a judge's *explanation* is more valuable than its score.

## Phase 5 — Evaluation

- **Manning et al., *Introduction to Information Retrieval*, Chapter 8** — evaluation in IR:
  precision, recall, MAP, nDCG. Pairs directly with our [EVALUATION.md](EVALUATION.md).
- Lavi et al. (2021), "conSultantBERT: Fine-tuned Siamese Sentence-BERT for Matching Jobs and
  Job Seekers" — arXiv:2109.06501. The domain paper: a real company (Randstad) doing exactly our
  task at scale, with fine-tuning. Good for seeing how far the "next step" beyond our project goes.

**After this phase you should be able to explain:** why accuracy is the wrong metric for ranking,
what nDCG rewards that P@k misses, and why the benchmark must be frozen before tuning.

---

## Notes

(Notes from each phase's explanation session get appended here.)
