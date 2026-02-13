"""Pytest configuration for array-api-typings tests."""

# Files under typing_tests/ are analyzed by mypy/pyright, not executed by pytest.
collect_ignore = ["typing_tests"]
