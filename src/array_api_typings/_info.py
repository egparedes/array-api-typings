"""Info namespace protocol for the Array API standard (2024.12)."""

from __future__ import annotations

from typing import Any, Protocol


class Info(Protocol):
    """Protocol for the object returned by ``__array_namespace_info__()``."""

    def capabilities(self) -> dict[str, Any]: ...
    def default_device(self) -> Any: ...
    def default_dtypes(
        self,
        *,
        device: Any | None = None,
    ) -> dict[str, Any]: ...
    def devices(self) -> list[Any]: ...
    def dtypes(
        self,
        *,
        device: Any | None = None,
        kind: str | tuple[str, ...] | None = None,
    ) -> dict[str, Any]: ...
