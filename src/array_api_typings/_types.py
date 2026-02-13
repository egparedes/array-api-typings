"""Core type definitions for the Array API standard (2024.12)."""

from __future__ import annotations

from typing import Any, Protocol, TypeVar, runtime_checkable

_T_co = TypeVar("_T_co", covariant=True)


@runtime_checkable
class NestedSequence(Protocol[_T_co]):
    """A recursive sequence of sequences (e.g., nested lists)."""

    def __getitem__(self, key: int, /) -> _T_co | NestedSequence[_T_co]: ...
    def __len__(self, /) -> int: ...


@runtime_checkable
class SupportsBufferProtocol(Protocol):
    """An object that supports the Python buffer protocol."""

    def __buffer__(self, flags: int, /) -> memoryview: ...


class finfo_object(Protocol):
    """Result type for the ``finfo`` function."""

    @property
    def bits(self) -> int: ...
    @property
    def eps(self) -> float: ...
    @property
    def max(self) -> float: ...
    @property
    def min(self) -> float: ...
    @property
    def smallest_normal(self) -> float: ...
    @property
    def dtype(self) -> Any: ...


class iinfo_object(Protocol):
    """Result type for the ``iinfo`` function."""

    @property
    def bits(self) -> int: ...
    @property
    def max(self) -> int: ...
    @property
    def min(self) -> int: ...
    @property
    def dtype(self) -> Any: ...


class Capabilities(Protocol):
    """Result from ``__array_namespace_info__().capabilities()``."""

    def __getitem__(self, key: str, /) -> Any: ...


class DefaultDataTypes(Protocol):
    """Result from ``__array_namespace_info__().default_dtypes()``."""

    def __getitem__(self, key: str, /) -> Any: ...


class DataTypes(Protocol):
    """Result from ``__array_namespace_info__().dtypes()``."""

    def __getitem__(self, key: str, /) -> Any: ...


# Type aliases for readability
Device = Any
DType = Any
PyCapsule = Any
Scalar = int | float | complex | bool
