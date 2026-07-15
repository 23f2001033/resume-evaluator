# Architecture

## The one idea that shapes everything

This project's core question is *"which matching technique is actually better, and by how much?"*
You can only answer that if every technique is **interchangeable** — same inputs, same output shape,
swapped with one flag. So the load-bearing design decision is a single interface that all engines
implement (the **Strategy pattern**):

```python
class MatchEngine(ABC):
    name: str

    @abstractmethod
    def match(self, resume: Resume, jd: JobDescription) -> MatchResult: ...
```

Everything else — CLI, API, benchmark — talks to `MatchEngine`, never to a concrete engine.
Adding engine #4 someday means writing one class, not touching the CLI/API/benchmark.

## System diagram

```
Resume file (PDF/DOCX/TXT)          JD text
        │                              │
        ▼                              ▼
   [Ingestion layer]  ── parse → normalize → Pydantic models
        │                              │
        └──────────┬───────────────────┘
                   ▼
        MatchEngine (ABC)
        ├── TfidfEngine        (Phase 2 — classical NLP)
        ├── EmbeddingEngine    (Phase 3 — sentence-transformers)
        └── LlmJudgeEngine     (Phase 4 — Ollama dev / Claude final)
                   │
                   ▼
        MatchResult { score 0-100, matched_skills, missing_skills,
                      per_section_scores, explanation }
                   │
        ┌──────────┼──────────────┐
        ▼          ▼              ▼
      CLI      FastAPI API    Evaluation harness
   (Phase 2+)   (Phase 6)     (Phase 5 — benchmarks all engines)
```

## Layers

### 1. Ingestion (`src/resume_evaluator/ingestion/`)
Turns messy real-world files into clean, typed data:

- **Parsers**: PDF (`pdfplumber`/`pypdf`), DOCX (`python-docx`), TXT. Output: raw text.
- **Section splitter**: heuristics that find skills / experience / education blocks in the raw text.
- **Models** (Pydantic): `Resume`, `JobDescription`. Typed models mean every layer downstream can
  trust its input shape — validation happens once, at the boundary.

Design rule: *parsing is quarantined here.* Engines never see file formats; they see `Resume` objects.

### 2. Engines (`src/resume_evaluator/engines/`)
Each engine answers "how well does this resume fit this JD?" using a different technology.
All return the same `MatchResult`, which forces a useful discipline: even the dumb TF-IDF engine
must say *which* skills matched and *which* are missing, and even the fancy LLM engine must
produce a comparable 0–100 score.

The LLM engine hides its provider behind a thin client interface, so the local dev model
(Ollama) and the final paid model (Claude) are a config change, not a code change.

### 3. Evaluation (`src/resume_evaluator/evaluation/`)
The benchmark treats matching as a **ranking problem**: given one JD and many resumes, a good
engine ranks the truly relevant resumes at the top. Metrics and methodology in
[EVALUATION.md](EVALUATION.md).

### 4. Interfaces (`cli.py`, `api/`)
- CLI first (Phase 2): forces the core to be importable, testable, UI-free.
- FastAPI later (Phase 6): a thin layer over the exact same core. If the API needs logic the CLI
  doesn't have, that logic is in the wrong place.

## Why src-layout?

The package lives in `src/resume_evaluator/` rather than `./resume_evaluator/`. With a flat
layout, `import resume_evaluator` from the repo root silently imports the *source folder* even if
the installed package is broken. src-layout makes that impossible: tests can only import what is
actually installed (`pip install -e .`), so packaging bugs surface immediately instead of on a
teammate's machine.
