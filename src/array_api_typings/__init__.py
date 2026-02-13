"""Python typing definitions for the Array API standard (2024.12).

This package provides Protocol-based type definitions for the
`Python Array API standard <https://data-apis.org/array-api/latest/>`_.

The main types exported are:

- :class:`Array` -- Protocol for array objects (satisfied by ``numpy.ndarray``, etc.)
- :class:`ArrayNamespace` -- Protocol for a full Array API namespace
- :class:`LinalgNamespace` -- Protocol for the ``linalg`` extension namespace
- :class:`FFTNamespace` -- Protocol for the ``fft`` extension namespace
- :class:`Info` -- Protocol for the inspection namespace

Usage example::

    from array_api_typings import Array

    def normalize(x: Array) -> Array:
        return x / (x ** 2).sum() ** 0.5
"""

from array_api_typings._array import Array as Array
from array_api_typings._array import IntegerArray as IntegerArray
from array_api_typings._fft import FFTNamespace as FFTNamespace
from array_api_typings._info import Info as Info
from array_api_typings._linalg import LinalgNamespace as LinalgNamespace
from array_api_typings._namespace import ArrayNamespace as ArrayNamespace
from array_api_typings._types import (
    Capabilities as Capabilities,
    DataTypes as DataTypes,
    DefaultDataTypes as DefaultDataTypes,
    NestedSequence as NestedSequence,
    SupportsBufferProtocol as SupportsBufferProtocol,
    finfo_object as finfo_object,
    iinfo_object as iinfo_object,
)

__all__ = [
    "Array",
    "ArrayNamespace",
    "IntegerArray",
    "Capabilities",
    "DataTypes",
    "DefaultDataTypes",
    "FFTNamespace",
    "Info",
    "LinalgNamespace",
    "NestedSequence",
    "SupportsBufferProtocol",
    "finfo_object",
    "iinfo_object",
]
