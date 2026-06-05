"""LengthUnit Protocol — 단위 계약 정의."""

from typing import Protocol


class LengthUnit(Protocol):
    """meter 기준 변환 계약."""

    @property
    def name(self) -> str:
        ...

    def to_meter(self, value: float) -> float:
        ...

    def from_meter(self, value: float) -> float:
        ...
