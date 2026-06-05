"""RatioLengthUnit — meter 기준 비율 단위 구현."""

from dataclasses import dataclass


@dataclass(frozen=True)
class RatioLengthUnit:
    """1 meter = from_meter_factor × unit."""

    unit_name: str
    from_meter_factor: float

    @property
    def name(self) -> str:
        return self.unit_name

    def to_meter(self, value: float) -> float:
        return value / self.from_meter_factor

    def from_meter(self, value: float) -> float:
        return value * self.from_meter_factor
