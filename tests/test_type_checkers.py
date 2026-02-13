"""Tests that run mypy and pyright on the typing test files.

These tests invoke the type checkers as subprocesses and verify that
the typing definitions are correct.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
TESTS_DIR = ROOT / "tests"
SRC_DIR = ROOT / "src"

# Typing test files that should pass without errors
TYPING_TEST_FILES = [
    TESTS_DIR / "typing_tests" / "test_array_protocol.py",
    TESTS_DIR / "typing_tests" / "test_namespace_functions.py",
]


def _run_type_checker(cmd: list[str], label: str) -> None:
    """Run a type checker subprocess and assert it passes."""
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )
    if result.returncode != 0:
        pytest.fail(
            f"{label} failed (exit code {result.returncode}):\n"
            f"STDOUT:\n{result.stdout}\n"
            f"STDERR:\n{result.stderr}"
        )


class TestMypy:
    """Run mypy on typing test files."""

    @pytest.mark.parametrize(
        "test_file",
        TYPING_TEST_FILES,
        ids=[f.stem for f in TYPING_TEST_FILES],
    )
    def test_mypy(self, test_file: Path) -> None:
        if not test_file.exists():
            pytest.skip(f"{test_file} does not exist")
        _run_type_checker(
            [
                sys.executable,
                "-m",
                "mypy",
                str(test_file),
                "--python-version",
                "3.12",
                "--no-error-summary",
            ],
            f"mypy {test_file.name}",
        )


class TestPyright:
    """Run pyright on typing test files."""

    @pytest.mark.parametrize(
        "test_file",
        TYPING_TEST_FILES,
        ids=[f.stem for f in TYPING_TEST_FILES],
    )
    def test_pyright(self, test_file: Path) -> None:
        if not test_file.exists():
            pytest.skip(f"{test_file} does not exist")
        _run_type_checker(
            [
                sys.executable,
                "-m",
                "pyright",
                str(test_file),
                "--pythonversion",
                "3.12",
            ],
            f"pyright {test_file.name}",
        )
