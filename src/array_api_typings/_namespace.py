"""Full namespace protocol for the Array API standard (2024.12).

Defines the structural type for an Array API-conformant namespace (module).
A conformant library like ``numpy`` should satisfy this protocol.
"""

from __future__ import annotations

from typing import Any, Protocol, Sequence

from array_api_typings._array import Array
from array_api_typings._fft import FFTNamespace
from array_api_typings._info import Info
from array_api_typings._linalg import LinalgNamespace
from array_api_typings._types import NestedSequence, SupportsBufferProtocol


class ArrayNamespace(Protocol):
    """Protocol describing a full Array API-conformant namespace.

    This covers constants, data types, creation functions, element-wise
    functions, statistical functions, linear algebra, manipulation, searching,
    set, sorting, utility, and inspection functions defined by the Array API
    2024.12 specification.
    """

    # ---- Version ----

    __array_api_version__: str

    # ---- Constants ----

    e: float
    inf: float
    nan: float
    newaxis: None
    pi: float

    # ---- Data types (as namespace attributes) ----

    bool: Any
    int8: Any
    int16: Any
    int32: Any
    int64: Any
    uint8: Any
    uint16: Any
    uint32: Any
    uint64: Any
    float32: Any
    float64: Any
    complex64: Any
    complex128: Any

    # ---- Extension namespaces ----

    linalg: LinalgNamespace
    fft: FFTNamespace

    # ---- Inspection ----

    def __array_namespace_info__(self) -> Info: ...

    # ======================================================================
    # Creation functions
    # ======================================================================

    def arange(
        self,
        start: int | float,
        /,
        stop: int | float | None = None,
        step: int | float = 1,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def asarray(
        self,
        obj: (
            Array
            | bool
            | int
            | float
            | complex
            | NestedSequence[bool | int | float | complex]
            | SupportsBufferProtocol
        ),
        /,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
        copy: bool | None = None,
    ) -> Array: ...

    def empty(
        self,
        shape: int | tuple[int, ...],
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def empty_like(
        self,
        x: Array,
        /,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def eye(
        self,
        n_rows: int,
        n_cols: int | None = None,
        /,
        *,
        k: int = 0,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def from_dlpack(
        self,
        x: object,
        /,
        *,
        device: Any | None = None,
        copy: bool | None = None,
    ) -> Array: ...

    def full(
        self,
        shape: int | tuple[int, ...],
        fill_value: bool | int | float | complex,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def full_like(
        self,
        x: Array,
        /,
        fill_value: bool | int | float | complex,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def linspace(
        self,
        start: int | float | complex,
        stop: int | float | complex,
        /,
        num: int,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
        endpoint: bool = True,
    ) -> Array: ...

    def meshgrid(self, *arrays: Array, indexing: str = "xy") -> list[Array]: ...

    def ones(
        self,
        shape: int | tuple[int, ...],
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def ones_like(
        self,
        x: Array,
        /,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def tril(self, x: Array, /, *, k: int = 0) -> Array: ...
    def triu(self, x: Array, /, *, k: int = 0) -> Array: ...

    def zeros(
        self,
        shape: int | tuple[int, ...],
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def zeros_like(
        self,
        x: Array,
        /,
        *,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    # ======================================================================
    # Data type functions
    # ======================================================================

    def astype(
        self,
        x: Array,
        dtype: Any,
        /,
        *,
        copy: bool = True,
        device: Any | None = None,
    ) -> Array: ...

    def can_cast(self, from_: Any, to: Any, /) -> bool: ...

    def finfo(self, type: Any, /) -> Any: ...
    def iinfo(self, type: Any, /) -> Any: ...

    def isdtype(self, dtype: Any, kind: Any) -> bool: ...
    def result_type(self, *arrays_and_dtypes: Array | Any) -> Any: ...

    # ======================================================================
    # Element-wise functions
    # ======================================================================

    # -- Unary functions --

    def abs(self, x: Array, /) -> Array: ...
    def acos(self, x: Array, /) -> Array: ...
    def acosh(self, x: Array, /) -> Array: ...
    def asin(self, x: Array, /) -> Array: ...
    def asinh(self, x: Array, /) -> Array: ...
    def atan(self, x: Array, /) -> Array: ...
    def atanh(self, x: Array, /) -> Array: ...
    def bitwise_invert(self, x: Array, /) -> Array: ...
    def ceil(self, x: Array, /) -> Array: ...
    def conj(self, x: Array, /) -> Array: ...
    def cos(self, x: Array, /) -> Array: ...
    def cosh(self, x: Array, /) -> Array: ...
    def exp(self, x: Array, /) -> Array: ...
    def expm1(self, x: Array, /) -> Array: ...
    def floor(self, x: Array, /) -> Array: ...
    def imag(self, x: Array, /) -> Array: ...
    def isfinite(self, x: Array, /) -> Array: ...
    def isinf(self, x: Array, /) -> Array: ...
    def isnan(self, x: Array, /) -> Array: ...
    def log(self, x: Array, /) -> Array: ...
    def log1p(self, x: Array, /) -> Array: ...
    def log2(self, x: Array, /) -> Array: ...
    def log10(self, x: Array, /) -> Array: ...
    def logical_not(self, x: Array, /) -> Array: ...
    def negative(self, x: Array, /) -> Array: ...
    def positive(self, x: Array, /) -> Array: ...
    def real(self, x: Array, /) -> Array: ...
    def reciprocal(self, x: Array, /) -> Array: ...
    def round(self, x: Array, /) -> Array: ...
    def sign(self, x: Array, /) -> Array: ...
    def signbit(self, x: Array, /) -> Array: ...
    def sin(self, x: Array, /) -> Array: ...
    def sinh(self, x: Array, /) -> Array: ...
    def square(self, x: Array, /) -> Array: ...
    def sqrt(self, x: Array, /) -> Array: ...
    def tan(self, x: Array, /) -> Array: ...
    def tanh(self, x: Array, /) -> Array: ...
    def trunc(self, x: Array, /) -> Array: ...

    # -- Binary functions --

    def add(self, x1: Array, x2: Array, /) -> Array: ...
    def atan2(self, x1: Array, x2: Array, /) -> Array: ...
    def bitwise_and(self, x1: Array, x2: Array, /) -> Array: ...
    def bitwise_left_shift(self, x1: Array, x2: Array, /) -> Array: ...
    def bitwise_or(self, x1: Array, x2: Array, /) -> Array: ...
    def bitwise_right_shift(self, x1: Array, x2: Array, /) -> Array: ...
    def bitwise_xor(self, x1: Array, x2: Array, /) -> Array: ...
    def copysign(self, x1: Array, x2: Array, /) -> Array: ...
    def divide(self, x1: Array, x2: Array, /) -> Array: ...
    def equal(self, x1: Array, x2: Array, /) -> Array: ...
    def floor_divide(self, x1: Array, x2: Array, /) -> Array: ...
    def greater(self, x1: Array, x2: Array, /) -> Array: ...
    def greater_equal(self, x1: Array, x2: Array, /) -> Array: ...
    def hypot(self, x1: Array, x2: Array, /) -> Array: ...
    def less(self, x1: Array, x2: Array, /) -> Array: ...
    def less_equal(self, x1: Array, x2: Array, /) -> Array: ...
    def logaddexp(self, x1: Array, x2: Array, /) -> Array: ...
    def logical_and(self, x1: Array, x2: Array, /) -> Array: ...
    def logical_or(self, x1: Array, x2: Array, /) -> Array: ...
    def logical_xor(self, x1: Array, x2: Array, /) -> Array: ...
    def maximum(self, x1: Array, x2: Array, /) -> Array: ...
    def minimum(self, x1: Array, x2: Array, /) -> Array: ...
    def multiply(self, x1: Array, x2: Array, /) -> Array: ...
    def nextafter(self, x1: Array, x2: Array, /) -> Array: ...
    def not_equal(self, x1: Array, x2: Array, /) -> Array: ...
    def pow(self, x1: Array, x2: Array, /) -> Array: ...
    def remainder(self, x1: Array, x2: Array, /) -> Array: ...
    def subtract(self, x1: Array, x2: Array, /) -> Array: ...

    # -- Other element-wise --

    def clip(
        self,
        x: Array,
        /,
        min: Array | int | float | None = None,
        max: Array | int | float | None = None,
    ) -> Array: ...

    # ======================================================================
    # Indexing functions
    # ======================================================================

    def take(
        self,
        x: Array,
        indices: Array,
        /,
        *,
        axis: int | None = None,
    ) -> Array: ...

    def take_along_axis(
        self,
        x: Array,
        indices: Array,
        /,
        *,
        axis: int = -1,
    ) -> Array: ...

    # ======================================================================
    # Linear algebra functions (main namespace)
    # ======================================================================

    def matmul(self, x1: Array, x2: Array, /) -> Array: ...
    def matrix_transpose(self, x: Array, /) -> Array: ...

    def tensordot(
        self,
        x1: Array,
        x2: Array,
        /,
        *,
        axes: int | tuple[Sequence[int], Sequence[int]] = 2,
    ) -> Array: ...

    def vecdot(
        self, x1: Array, x2: Array, /, *, axis: int = -1
    ) -> Array: ...

    # ======================================================================
    # Manipulation functions
    # ======================================================================

    def broadcast_arrays(self, *arrays: Array) -> list[Array]: ...

    def broadcast_to(
        self, x: Array, /, shape: tuple[int, ...]
    ) -> Array: ...

    def concat(
        self,
        arrays: tuple[Array, ...] | list[Array],
        /,
        *,
        axis: int | None = 0,
    ) -> Array: ...

    def expand_dims(
        self, x: Array, /, *, axis: int = 0
    ) -> Array: ...

    def flip(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
    ) -> Array: ...

    def moveaxis(
        self,
        x: Array,
        source: int | tuple[int, ...],
        destination: int | tuple[int, ...],
        /,
    ) -> Array: ...

    def permute_dims(
        self, x: Array, /, axes: tuple[int, ...]
    ) -> Array: ...

    def repeat(
        self,
        x: Array,
        repeats: int | Array,
        /,
        *,
        axis: int | None = None,
    ) -> Array: ...

    def reshape(
        self,
        x: Array,
        /,
        shape: tuple[int, ...],
        *,
        copy: bool | None = None,
    ) -> Array: ...

    def roll(
        self,
        x: Array,
        /,
        shift: int | tuple[int, ...],
        *,
        axis: int | tuple[int, ...] | None = None,
    ) -> Array: ...

    def squeeze(
        self, x: Array, /, axis: int | tuple[int, ...]
    ) -> Array: ...

    def stack(
        self,
        arrays: tuple[Array, ...] | list[Array],
        /,
        *,
        axis: int = 0,
    ) -> Array: ...

    def tile(
        self, x: Array, repetitions: tuple[int, ...], /
    ) -> Array: ...

    def unstack(
        self, x: Array, /, *, axis: int = 0
    ) -> tuple[Array, ...]: ...

    # ======================================================================
    # Searching functions
    # ======================================================================

    def argmax(
        self,
        x: Array,
        /,
        *,
        axis: int | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def argmin(
        self,
        x: Array,
        /,
        *,
        axis: int | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def count_nonzero(
        self,
        x: Array,
        /,
        *,
        axis: int | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def nonzero(self, x: Array, /) -> tuple[Array, ...]: ...

    def searchsorted(
        self,
        x1: Array,
        x2: Array,
        /,
        *,
        side: str = "left",
        sorter: Array | None = None,
    ) -> Array: ...

    def where(
        self, condition: Array, x1: Array, x2: Array, /
    ) -> Array: ...

    # ======================================================================
    # Set functions
    # ======================================================================

    def unique_all(
        self, x: Array, /
    ) -> tuple[Array, Array, Array, Array]: ...

    def unique_counts(self, x: Array, /) -> tuple[Array, Array]: ...
    def unique_inverse(self, x: Array, /) -> tuple[Array, Array]: ...
    def unique_values(self, x: Array, /) -> Array: ...

    # ======================================================================
    # Sorting functions
    # ======================================================================

    def argsort(
        self,
        x: Array,
        /,
        *,
        axis: int = -1,
        descending: bool = False,
        stable: bool = True,
    ) -> Array: ...

    def sort(
        self,
        x: Array,
        /,
        *,
        axis: int = -1,
        descending: bool = False,
        stable: bool = True,
    ) -> Array: ...

    # ======================================================================
    # Statistical functions
    # ======================================================================

    def cumulative_sum(
        self,
        x: Array,
        /,
        *,
        axis: int | None = None,
        dtype: Any | None = None,
        include_initial: bool = False,
    ) -> Array: ...

    def cumulative_prod(
        self,
        x: Array,
        /,
        *,
        axis: int | None = None,
        dtype: Any | None = None,
        include_initial: bool = False,
    ) -> Array: ...

    def max(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def mean(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def min(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def prod(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        dtype: Any | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def std(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        correction: int | float = 0.0,
        keepdims: bool = False,
    ) -> Array: ...

    def sum(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        dtype: Any | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def var(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        correction: int | float = 0.0,
        keepdims: bool = False,
    ) -> Array: ...

    # ======================================================================
    # Utility functions
    # ======================================================================

    def all(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def any(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        keepdims: bool = False,
    ) -> Array: ...

    def diff(
        self,
        x: Array,
        /,
        *,
        axis: int = -1,
        n: int = 1,
        prepend: Array | None = None,
        append: Array | None = None,
    ) -> Array: ...
