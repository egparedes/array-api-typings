"""Static typing tests for Array API namespace functions with numpy.

This file is analyzed by mypy and pyright. All statements should
type-check without errors.
"""

from __future__ import annotations

from typing import Any

import numpy as np

from array_api_typings import Array

# ---------------------------------------------------------------------------
# Creation functions (called directly on numpy)
# ---------------------------------------------------------------------------

# zeros / ones / empty
z: np.ndarray[Any, Any] = np.zeros((3, 4))
o: np.ndarray[Any, Any] = np.ones((2, 3), dtype=np.float32)
e: np.ndarray[Any, Any] = np.empty((5,))

# zeros_like / ones_like / empty_like
zl = np.zeros_like(z)
ol = np.ones_like(o)
el = np.empty_like(e)

# full / full_like
f = np.full((3, 3), 7.0)
fl = np.full_like(f, 0.0)

# arange / linspace
ar = np.arange(0, 10, 2)
ls = np.linspace(0.0, 1.0, 50)

# eye
ey = np.eye(4)

# meshgrid
mg = np.meshgrid(np.arange(3), np.arange(4))

# asarray
aa = np.asarray([1, 2, 3])

# tril / triu
mat = np.ones((4, 4))
tl = np.tril(mat)
tu = np.triu(mat, k=1)

# ---------------------------------------------------------------------------
# Element-wise functions
# ---------------------------------------------------------------------------

arr = np.array([1.0, 2.0, 3.0, 4.0])

abs_r = np.abs(arr)
sqrt_r = np.sqrt(arr)
exp_r = np.exp(arr)
log_r = np.log(arr)
sin_r = np.sin(arr)
cos_r = np.cos(arr)
tan_r = np.tan(arr)

# Binary element-wise
a = np.array([1.0, 2.0])
b = np.array([3.0, 4.0])

add_r = np.add(a, b)
sub_r = np.subtract(a, b)
mul_r = np.multiply(a, b)
div_r = np.divide(a, b)
pow_r = np.power(a, b)
max_r = np.maximum(a, b)
min_r = np.minimum(a, b)

# Comparison
eq_r = np.equal(a, b)
ne_r = np.not_equal(a, b)
lt_r = np.less(a, b)

# Logical
bool_arr = np.array([True, False, True])
not_r = np.logical_not(bool_arr)

# ---------------------------------------------------------------------------
# Statistical functions
# ---------------------------------------------------------------------------

sum_r = np.sum(arr)
mean_r = np.mean(arr)
std_r = np.std(arr)
var_r = np.var(arr)
max_stat = np.max(arr)
min_stat = np.min(arr)
prod_r = np.prod(arr)

# With axis
arr2d = np.array([[1.0, 2.0], [3.0, 4.0]])
sum_axis = np.sum(arr2d, axis=0)
mean_axis = np.mean(arr2d, axis=1)

# Cumulative
cumsum_r = np.cumulative_sum(arr2d, axis=0)

# ---------------------------------------------------------------------------
# Manipulation functions
# ---------------------------------------------------------------------------

reshaped = np.reshape(arr, (2, 2))
expanded = np.expand_dims(arr, axis=0)
squeezed = np.squeeze(expanded)
stacked = np.stack([a, b])
concatenated = np.concat([a, b])
flipped = np.flip(arr)
rolled = np.roll(arr, 2)
transposed = np.matrix_transpose(arr2d)

# ---------------------------------------------------------------------------
# Sorting / searching
# ---------------------------------------------------------------------------

sorted_r = np.sort(arr)
argsorted = np.argsort(arr)
argmax_r = np.argmax(arr)
argmin_r = np.argmin(arr)
where_r = np.where(arr > 2.0, a, b)

# ---------------------------------------------------------------------------
# Linear algebra (main namespace)
# ---------------------------------------------------------------------------

matmul_r = np.matmul(arr2d, arr2d)
vecdot_r = np.vecdot(a, b)

# ---------------------------------------------------------------------------
# Data type functions
# ---------------------------------------------------------------------------

astyped = np.astype(arr, np.float32)
can = np.can_cast(np.float32, np.float64)
fi = np.finfo(np.float64)
ii = np.iinfo(np.int32)

# finfo properties
fi_bits: int = fi.bits
fi_eps: float = float(fi.eps)
fi_max: float = float(fi.max)

# iinfo properties
ii_bits: int = ii.bits
ii_max: int = ii.max
ii_min: int = ii.min

# isdtype
is_float = np.isdtype(np.float64, "real floating")

# ---------------------------------------------------------------------------
# Utility functions
# ---------------------------------------------------------------------------

all_r = np.all(bool_arr)
any_r = np.any(bool_arr)
diff_r = np.diff(arr)

# ---------------------------------------------------------------------------
# Set functions
# ---------------------------------------------------------------------------

uv = np.unique_values(np.array([1, 2, 2, 3]))

# ---------------------------------------------------------------------------
# Linalg extension
# ---------------------------------------------------------------------------

inv_r = np.linalg.inv(arr2d)
det_r = np.linalg.det(arr2d)
eigh_vals, eigh_vecs = np.linalg.eigh(arr2d)
svd_u, svd_s, svd_vh = np.linalg.svd(arr2d)
norm_r = np.linalg.vector_norm(a)
outer_r = np.linalg.outer(a, b)
qr_q, qr_r = np.linalg.qr(arr2d)
chol = np.linalg.cholesky(np.eye(3))
