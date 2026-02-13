"""Linear algebra extension namespace protocol for the Array API (2024.12)."""

from __future__ import annotations

from typing import Any, Protocol

from array_api_typings._array import Array


class LinalgNamespace(Protocol):
    """Protocol for the ``linalg`` extension namespace."""

    def cholesky(self, x: Array, /, *, upper: bool = False) -> Array: ...
    def cross(self, x1: Array, x2: Array, /, *, axis: int = -1) -> Array: ...
    def det(self, x: Array, /) -> Array: ...
    def diagonal(self, x: Array, /, *, offset: int = 0) -> Array: ...

    def eigh(self, x: Array, /) -> tuple[Array, Array]: ...
    def eigvalsh(self, x: Array, /) -> Array: ...

    def inv(self, x: Array, /) -> Array: ...
    def matmul(self, x1: Array, x2: Array, /) -> Array: ...

    def matrix_norm(
        self,
        x: Array,
        /,
        *,
        keepdims: bool = False,
        ord: int | float | str | None = "fro",
    ) -> Array: ...

    def matrix_power(self, x: Array, n: int, /) -> Array: ...
    def matrix_rank(
        self, x: Array, /, *, rtol: float | Array | None = None
    ) -> Array: ...
    def matrix_transpose(self, x: Array, /) -> Array: ...
    def outer(self, x1: Array, x2: Array, /) -> Array: ...
    def pinv(
        self, x: Array, /, *, rtol: float | Array | None = None
    ) -> Array: ...

    def qr(
        self, x: Array, /, *, mode: str = "reduced"
    ) -> tuple[Array, Array]: ...

    def slogdet(self, x: Array, /) -> tuple[Array, Array]: ...
    def solve(self, x1: Array, x2: Array, /) -> Array: ...

    def svd(
        self, x: Array, /, *, full_matrices: bool = True
    ) -> tuple[Array, Array, Array]: ...
    def svdvals(self, x: Array, /) -> Array: ...

    def tensordot(
        self,
        x1: Array,
        x2: Array,
        /,
        *,
        axes: int | tuple[list[int], list[int]] = 2,
    ) -> Array: ...

    def trace(
        self, x: Array, /, *, offset: int = 0, dtype: Any | None = None
    ) -> Array: ...

    def vecdot(
        self, x1: Array, x2: Array, /, *, axis: int = -1
    ) -> Array: ...

    def vector_norm(
        self,
        x: Array,
        /,
        *,
        axis: int | tuple[int, ...] | None = None,
        keepdims: bool = False,
        ord: int | float = 2,
    ) -> Array: ...
