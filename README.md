# Resume Evaluator

Matches real resumes against job descriptions — built as a **learning project** that implements
three generations of matching technology and benchmarks them against each other:

| Generation | Engine | What it teaches |
|---|---|---|
| 1. Classical NLP | TF-IDF + skill overlap | Bag-of-words, IDF weighting, cosine similarity — roughly what real ATS systems do |
| 2. Semantic search | Sentence embeddings | Neural text representations, why meaning beats keywords |
| 3. LLM-as-judge | Rubric-prompted LLM | Prompt design, structured outputs, judge biases and their mitigations |

All three implement one common `MatchEngine` interface, so the same resume/JD pair can be
scored by each and the results compared honestly on a labeled benchmark
(Precision@k, MRR, nDCG — see [docs/EVALUATION.md](docs/EVALUATION.md)).

## Status

| Phase | Deliverable | Status |
|---|---|---|
| 0 | Repo, scaffold, documentation | ✅ done |
| 1 | Ingestion: PDF/DOCX parsing, data models, datasets | ⬜ |
| 2 | TF-IDF engine + CLI | ⬜ |
| 3 | Embedding engine | ⬜ |
| 4 | LLM-as-judge engine | ⬜ |
| 5 | Evaluation harness + benchmark results | ⬜ |
| 6 | FastAPI + web UI | ⬜ |
| 7 | Tests, CI, polish | ⬜ |

## Quickstart

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -e ".[dev]"
resume-eval                     # prints version (engines arrive in Phase 2)
pytest                          # run tests
```

## Documentation

- [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) — system design and why it's shaped this way
- [docs/DECISIONS.md](docs/DECISIONS.md) — architecture decision records (ADRs)
- [docs/EVALUATION.md](docs/EVALUATION.md) — how we measure whether a matcher is any good
- [docs/LEARNING.md](docs/LEARNING.md) — reading list: papers and book chapters per phase
