# Evaluation: how we know whether a matcher is any good

A matcher that outputs "87/100" is meaningless until you can answer: *compared to what, measured how?*
This document is the methodology. It is written **before** the engines exist, on purpose — deciding
how to measure after seeing results is how you fool yourself.

## Framing: matching is a ranking problem

We don't primarily ask "is this score correct?" (nobody knows the true score of a resume).
We ask: **given one job description and a pool of resumes, does the engine rank the truly
relevant resumes above the irrelevant ones?** That's measurable.

## Ground truth

The Kaggle resume dataset labels each resume with a category (Data Science, HR, Advocate, ...).
We pair JDs of known categories against the resume pool:

- A "Data Science" resume is **relevant** to a Data Science JD, **irrelevant** to an HR JD.

This is a *proxy* label — coarse, but honest and reproducible. Its known weakness: it can't
distinguish a great DS resume from a mediocre DS resume. We note this and live with it
(a human-labeled fine-grained set is future work).

## Metrics (each with the intuition, not just the formula)

For one JD, the engine scores all N resumes and we sort descending. Let `rel(i) ∈ {0,1}` be
whether the resume at rank *i* is truly relevant.

### Precision@k — "of the top k, how many are right?"
```
P@k = (# relevant in top k) / k
```
The recruiter's-eye metric: if a recruiter reads only the top 10, P@10 is the fraction of their
time not wasted.

### Recall@k — "of all the right ones, how many made the top k?"
```
R@k = (# relevant in top k) / (total # relevant)
```
The candidate's-eye metric: a qualified candidate ranked #47 was failed by the system even if
P@10 looks fine.

### MRR — "how deep do I dig before the first good one?"
```
MRR = mean over queries of 1 / (rank of first relevant result)
```
First relevant at rank 1 → 1.0; at rank 4 → 0.25. Punishes engines that bury the first good hit.

### nDCG@k — "are the best ones at the very top?" (the headline metric)
DCG discounts each relevant result by how deep it sits (log₂ of its rank):
```
DCG@k  = Σ  rel(i) / log2(i + 1)   for i = 1..k
nDCG@k = DCG@k / IDCG@k            (IDCG = DCG of the perfect ordering, so 1.0 = perfect)
```
Unlike P@k, it cares about *order within* the top k: relevant at rank 1 beats relevant at rank 9.
This is the standard headline metric in information retrieval, and it's ours too.

### Spearman correlation between engines
Do TF-IDF and the LLM even *agree* on the ordering? Low correlation between two engines with
similar nDCG means they succeed on different pairs — interesting, and a hint that combining
them might win.

### Cost and latency
Every benchmark row also records seconds/evaluation and $/evaluation. An engine that's +2 nDCG
points but 1000× the cost is a real trade-off, and the table must show it.

## Rules for honest measurement

1. **Fix the benchmark set before tuning anything.** Tuning on the test set is the cardinal sin —
   the score becomes a measure of your tuning, not the engine.
2. **Same inputs for every engine.** Identical parsed text, identical resume pool.
3. **Report the failures.** If embeddings don't beat TF-IDF, that result gets committed and
   investigated, not reran until it flips.
4. **Seed everything seedable** so runs are reproducible.

## Deliverable (Phase 5)

`python -m resume_evaluator.evaluation.benchmark` → one table, committed into this file and README:

| Engine | nDCG@10 | P@5 | MRR | sec/eval | $/eval |
|---|---|---|---|---|---|
| TF-IDF | ? | ? | ? | ? | ~0 |
| Embeddings | ? | ? | ? | ? | ~0 |
| LLM-judge (local) | ? | ? | ? | ? | ~0 |
| LLM-judge (Claude) | ? | ? | ? | ? | ? |
