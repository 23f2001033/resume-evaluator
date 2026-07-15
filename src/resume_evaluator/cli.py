"""Command-line entry point.

The real `match` command arrives in Phase 2 alongside the first engine.
For now this only proves the packaging works: after `pip install -e .`
the `resume-eval` command exists on PATH and imports the package.
"""

from resume_evaluator import __version__


def main() -> None:
    print(f"resume-eval {__version__}")
    print("Engines arrive in Phase 2. See docs/ARCHITECTURE.md for the roadmap.")
