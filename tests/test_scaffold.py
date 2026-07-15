"""Scaffold sanity checks: the package installs and imports cleanly."""

import resume_evaluator
from resume_evaluator import cli


def test_version_is_set():
    assert resume_evaluator.__version__ == "0.1.0"


def test_cli_main_runs(capsys):
    cli.main()
    out = capsys.readouterr().out
    assert "resume-eval 0.1.0" in out
