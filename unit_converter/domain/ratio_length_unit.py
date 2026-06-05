"""RatioLengthUnit — meter 기준 비율 단위 구현."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RatioLengthUnit:
    """1 unit = meters_per_unit meters."""

    unit_name: str
    meters_per_unit: float

    @classmethod
    def from_meters_per_unit(cls, unit_name: str, meters_per_unit: float) -> RatioLengthUnit:
        """등록 시 meters_per_unit 직접 지정 (역산 오차 방지)."""
        return cls(unit_name=unit_name, meters_per_unit=meters_per_unit)

    @classmethod
    def from_config_factor(cls, unit_name: str, from_meter_factor: float) -> RatioLengthUnit:
        """설정 파일 from_meter_factor 로드."""
        return cls(unit_name=unit_name, meters_per_unit=1.0 / from_meter_factor)

    @property
    def name(self) -> str:
        return self.unit_name

    @property
    def from_meter_factor(self) -> float:
        return 1.0 / self.meters_per_unit

    def to_meter(self, value: float) -> float:
        return value * self.meters_per_unit

    def from_meter(self, value: float) -> float:
        return value / self.meters_per_unit
