"""Converter — meter 기준 변환 (SRP: 변환만)."""


class Converter:
    """Registry 기반 단위 변환."""

    def __init__(self, registry) -> None:
        ...

    def convert_all(self, value: float, from_unit: str):
        ...
