"""ConversionResult — 변환 결과 도메인 타입."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ConversionResult:
    """단일 단위 변환 결과."""

    unit: str
    value: float


def results_to_dict(results: list[ConversionResult]) -> dict[str, float]:
    """ConversionResult 목록을 unit→value dict로 변환."""
    return {result.unit: result.value for result in results}
