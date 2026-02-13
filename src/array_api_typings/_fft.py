"""FFT extension namespace protocol for the Array API standard (2024.12)."""

from __future__ import annotations

from typing import Any, Protocol, Sequence

from array_api_typings._array import Array


class FFTNamespace(Protocol):
    """Protocol for the ``fft`` extension namespace."""

    def fft(
        self,
        x: Array,
        /,
        *,
        n: int | None = None,
        axis: int = -1,
        norm: str = "backward",
    ) -> Array: ...

    def ifft(
        self,
        x: Array,
        /,
        *,
        n: int | None = None,
        axis: int = -1,
        norm: str = "backward",
    ) -> Array: ...

    def fftn(
        self,
        x: Array,
        /,
        *,
        s: Sequence[int] | None = None,
        axes: Sequence[int] | None = None,
        norm: str = "backward",
    ) -> Array: ...

    def ifftn(
        self,
        x: Array,
        /,
        *,
        s: Sequence[int] | None = None,
        axes: Sequence[int] | None = None,
        norm: str = "backward",
    ) -> Array: ...

    def rfft(
        self,
        x: Array,
        /,
        *,
        n: int | None = None,
        axis: int = -1,
        norm: str = "backward",
    ) -> Array: ...

    def irfft(
        self,
        x: Array,
        /,
        *,
        n: int | None = None,
        axis: int = -1,
        norm: str = "backward",
    ) -> Array: ...

    def rfftn(
        self,
        x: Array,
        /,
        *,
        s: Sequence[int] | None = None,
        axes: Sequence[int] | None = None,
        norm: str = "backward",
    ) -> Array: ...

    def irfftn(
        self,
        x: Array,
        /,
        *,
        s: Sequence[int] | None = None,
        axes: Sequence[int] | None = None,
        norm: str = "backward",
    ) -> Array: ...

    def hfft(
        self,
        x: Array,
        /,
        *,
        n: int | None = None,
        axis: int = -1,
        norm: str = "backward",
    ) -> Array: ...

    def ihfft(
        self,
        x: Array,
        /,
        *,
        n: int | None = None,
        axis: int = -1,
        norm: str = "backward",
    ) -> Array: ...

    def fftfreq(
        self,
        n: int,
        /,
        *,
        d: float = 1.0,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def rfftfreq(
        self,
        n: int,
        /,
        *,
        d: float = 1.0,
        dtype: Any | None = None,
        device: Any | None = None,
    ) -> Array: ...

    def fftshift(
        self,
        x: Array,
        /,
        *,
        axes: int | Sequence[int] | None = None,
    ) -> Array: ...

    def ifftshift(
        self,
        x: Array,
        /,
        *,
        axes: int | Sequence[int] | None = None,
    ) -> Array: ...
