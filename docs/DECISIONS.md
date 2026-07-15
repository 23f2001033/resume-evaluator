# Architecture Decision Records (ADRs)

An ADR is a short note written **at the moment a significant choice is made**, recording the
context, the options considered, the decision, and — most importantly — *why*. Six months from
now, "why did we do it this way?" has a findable answer, and reversing a decision means knowing
what you're giving up.

Rules for this project:
- Every significant choice gets an ADR **before or with** the code that implements it.
- Aman is the decision-maker: ADRs proposed by Claude are marked *proposed* until Aman approves.
- ADRs are never deleted. A reversed decision gets a new ADR that supersedes the old one.

---

## ADR-0001: Staged pipeline of three comparable engines

- **Status**: Accepted (decided by Aman, 2026-07-15)
- **Context**: Learning project. The goal is understanding matching technology, not just shipping a matcher.
- **Options**: (a) staged pipeline TF-IDF → embeddings → LLM, (b) embeddings only, (c) LLM-only, (d) classical NLP only.
- **Decision**: (a) — build all three generations behind one `MatchEngine` interface and benchmark them against each other.
- **Why**: Each technique's value is only visible next to its predecessor's failure. Building the baseline first shows *why* embeddings exist; benchmarking shows *whether* the LLM's cost buys accuracy.

## ADR-0002: CLI first, then FastAPI + minimal web UI

- **Status**: Accepted (decided by Aman, 2026-07-15)
- **Context**: Interface choice decides which engineering skills get practiced beyond ML.
- **Options**: (a) CLI → FastAPI + simple UI, (b) Streamlit, (c) full FastAPI + React, (d) CLI only.
- **Decision**: (a).
- **Why**: A CLI forces the core logic to be importable and UI-free; wrapping it in FastAPI later teaches API design, validation, and separation of concerns. Streamlit hides the backend; React would slow the ML learning.

## ADR-0003: Local/free LLM for development, paid API for the final run

- **Status**: Accepted (decided by Aman, 2026-07-15)
- **Context**: The LLM-as-judge engine needs many iterations during development; paid APIs charge per call.
- **Options**: (a) free/local only, (b) paid API only, (c) local for dev + paid for final benchmark, (d) skip the LLM stage.
- **Decision**: (c) — Ollama (or a free-tier API) during development, Claude for the final benchmark run.
- **Why**: Iteration must be free or experimentation stops. Quality of the final comparison matters once, at the end. The provider hides behind a client interface so the swap is configuration.

## ADR-0004: Public datasets as the benchmark corpus

- **Status**: Accepted (decided by Aman, 2026-07-15)
- **Context**: "Is it good?" needs many labeled resume/JD pairs; a single personal resume can't measure anything statistically.
- **Options**: (a) public datasets (Kaggle resumes + JDs), (b) own resume + real JDs, (c) synthetic LLM-generated data.
- **Decision**: (a), with Aman's own resume kept as a demo case on top.
- **Why**: Real messy data exercises the parsers and gives category labels usable as relevance ground truth. Synthetic data is cleaner than reality and can flatter the system.

## ADR-0005: Python 3.11, src-layout, setuptools, ruff, pytest

- **Status**: Proposed by Claude — awaiting Aman's approval
- **Context**: Phase 0 needs a project skeleton and tooling before any feature code.
- **Options considered**: flat layout vs src-layout; setuptools vs hatchling/poetry; ruff vs flake8+black+isort.
- **Decision**: src-layout (see ARCHITECTURE.md for why); setuptools because it's the boring default with nothing to learn that isn't transferable; ruff because it replaces three tools (linter, formatter, import sorter) with one fast one; pytest as the de-facto standard test runner.
- **Why**: Tooling should be invisible in a learning project — pick defaults with the largest communities so every error message is googleable.
