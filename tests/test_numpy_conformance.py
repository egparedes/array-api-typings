"""Tests that verify numpy satisfies the Array API typing protocols.

These tests work at two levels:
1. Runtime tests (pytest) -- verify basic protocol satisfaction
2. Static type-checking tests (mypy/pyright) -- verify type inference

Run with:
    pytest tests/
    mypy tests/
    pyright tests/
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import numpy as np
import pytest

from array_api_typings import Array


# ---------------------------------------------------------------------------
# Helper: accept an Array-protocol object and return one
# ---------------------------------------------------------------------------

def accepts_array(x: Array) -> Array:
    """A function typed with the Array protocol."""
    return x


def array_add(x: Array, y: Array) -> Array:
    """Typed addition of two arrays."""
    return x + y


def array_properties(x: Array) -> tuple[int, tuple[int, ...], int]:
    """Access standard Array properties."""
    return x.ndim, x.shape, x.size


# ---------------------------------------------------------------------------
# Runtime protocol conformance tests
# ---------------------------------------------------------------------------

class TestArrayProtocol:
    """Runtime checks that numpy.ndarray satisfies the Array protocol."""

    def test_isinstance_check(self) -> None:
        arr = np.array([1, 2, 3])
        assert isinstance(arr, Array)

    def test_accepts_array(self) -> None:
        arr = np.zeros((3, 4))
        result = accepts_array(arr)
        assert result is arr

    def test_array_add(self) -> None:
        a = np.array([1.0, 2.0, 3.0])
        b = np.array([4.0, 5.0, 6.0])
        result = array_add(a, b)
        np.testing.assert_array_equal(result, [5.0, 7.0, 9.0])

    def test_array_properties(self) -> None:
        arr = np.zeros((2, 3, 4))
        ndim, shape, size = array_properties(arr)
        assert ndim == 3
        assert shape == (2, 3, 4)
        assert size == 24

    def test_dtype_property(self) -> None:
        arr = np.array([1.0], dtype=np.float64)
        _ = arr.dtype  # Should work at runtime

    def test_arithmetic_operators(self) -> None:
        a = np.array([1.0, 2.0])
        b = np.array([3.0, 4.0])

        _ = a + b
        _ = a - b
        _ = a * b
        _ = a / b
        _ = a ** b
        _ = a // b
        _ = a % b
        _ = +a
        _ = -a
        _ = abs(a)

    def test_comparison_operators(self) -> None:
        a = np.array([1, 2, 3])
        b = np.array([2, 2, 2])

        _ = a < b
        _ = a <= b
        _ = a > b
        _ = a >= b
        _ = a == b
        _ = a != b

    def test_scalar_operations(self) -> None:
        a = np.array([1.0, 2.0, 3.0])
        _ = a + 1.0
        _ = a * 2
        _ = a / 3.0
        _ = a ** 2

    def test_matmul(self) -> None:
        a = np.eye(3)
        b = np.ones((3, 2))
        _ = a @ b

    def test_transpose(self) -> None:
        a = np.zeros((3, 4))
        _ = a.T
        _ = a.mT


# ---------------------------------------------------------------------------
# Static type-checking tests
# ---------------------------------------------------------------------------

if TYPE_CHECKING:
    # These statements are only evaluated by the type checker, not at runtime.
    # If these cause type errors, the protocol definitions are wrong.

    _arr: np.ndarray[Any, np.dtype[np.float64]] = np.array([1.0, 2.0])

    # Array can be assigned from ndarray
    _typed: Array = _arr

    # Properties return expected types
    _ndim: int = _arr.ndim
    _shape: tuple[int, ...] = _arr.shape
    _size: int = _arr.size

    # Arithmetic returns arrays
    _sum_result = _arr + _arr
    _scalar_result = _arr * 2.0

    # Comparison returns arrays
    _cmp_result = _arr > 0

    # Transpose
    _t = _arr.T
    _mt = _arr.mT

    # Can pass ndarray where Array is expected
    _fn_result: Array = accepts_array(_arr)

    from typing import Any
