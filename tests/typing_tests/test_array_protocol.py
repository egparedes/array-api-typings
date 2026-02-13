"""Static typing tests for the Array protocol with numpy.

This file is NOT executed as a pytest test. Instead, it is analyzed by
mypy and pyright. All statements should type-check without errors.
"""

from __future__ import annotations

from typing import Any, TypeVar

import numpy as np

from array_api_typings import Array, IntegerArray

# ---------------------------------------------------------------------------
# 1. numpy.ndarray satisfies the Array protocol
# ---------------------------------------------------------------------------

# np.array() returns ndarray with generic dtype -> satisfies Array
arr = np.array([1.0, 2.0, 3.0])

# Assignment to Array-typed variable must work
typed_arr: Array = arr

# np.zeros returns float64-specific ndarray -> also satisfies Array
arr_f64 = np.zeros((3, 4))
typed_f64: Array = arr_f64


# ---------------------------------------------------------------------------
# 2. Functions typed with Array accept numpy arrays
# ---------------------------------------------------------------------------

def my_func(x: Array) -> Array:
    return x + x


result = my_func(arr)
result_f64 = my_func(arr_f64)


def normalize(x: Array) -> Array:
    return x / (x * x)


norm_result = normalize(arr)


# ---------------------------------------------------------------------------
# 3. Array properties have correct types
# ---------------------------------------------------------------------------

ndim_val: int = arr.ndim
shape_val: tuple[int, ...] = arr.shape
size_val: int = arr.size
t_val = arr.T
mt_val = arr.mT


# ---------------------------------------------------------------------------
# 4. Arithmetic operators
# ---------------------------------------------------------------------------

a = np.array([1.0, 2.0, 3.0])
b = np.array([4.0, 5.0, 6.0])

add_result = a + b
sub_result = a - b
mul_result = a * b
div_result = a / b
pow_result = a ** b
floordiv_result = a // b
mod_result = a % b

neg_result = -a
pos_result = +a
abs_result = abs(a)

# Scalar operations
scalar_add = a + 1.0
scalar_mul = a * 2
scalar_div = a / 3.0
scalar_pow = a ** 2

# Matrix multiply
mat_a = np.eye(3)
mat_b = np.ones((3, 2))
matmul_result = mat_a @ mat_b


# ---------------------------------------------------------------------------
# 5. Comparison operators
# ---------------------------------------------------------------------------

lt_result = a < b
le_result = a <= b
gt_result = a > b
ge_result = a >= b
eq_result = a == b
ne_result = a != b


# ---------------------------------------------------------------------------
# 6. Conversion methods
# ---------------------------------------------------------------------------

scalar_arr = np.array(42.0)
bool_val: bool = bool(scalar_arr)
int_val: int = int(scalar_arr)
float_val: float = float(scalar_arr)
complex_val: complex = complex(scalar_arr)


# ---------------------------------------------------------------------------
# 7. Indexing
# ---------------------------------------------------------------------------

indexed = arr[0]
sliced = arr[1:]
arr_copy = arr[:]


# ---------------------------------------------------------------------------
# 8. Generic function accepting Array bound
# ---------------------------------------------------------------------------

A = TypeVar("A", bound=Array)


def identity(x: A) -> A:
    return x


# When called with ndarray, return type should be ndarray
np_result = identity(arr)


# ---------------------------------------------------------------------------
# 9. IntegerArray protocol for bitwise operators
# ---------------------------------------------------------------------------

# Use generic ndarray (not dtype-specific) since numpy's stubs restrict
# bitwise operators to specific dtype categories.
int_arr = np.array([1, 2, 3])
typed_int: IntegerArray = int_arr

# Bitwise operations work on generic arrays
inv_result = ~int_arr
and_result = int_arr & int_arr
or_result = int_arr | int_arr
xor_result = int_arr ^ int_arr
lshift_result = int_arr << 1
rshift_result = int_arr >> 1

# __index__ works on integer scalars
int_scalar = np.int64(5)
index_val: int = int_scalar.__index__()
