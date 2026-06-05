"""Converter — meter 기준 변환 (SRP: 변환만)."""

from unit_converter.domain.conversion_result import ConversionResult
from unit_converter.domain.unit_registry import UnitRegistry


class Converter:
    """Registry 기반 단위 변환."""

    def __init__(self, registry: UnitRegistry) -> None:
        self._registry = registry

    def convert_all(self, value: float, from_unit: str) -> list[ConversionResult]:
        source = self._registry.lookup(from_unit)
        meter_value = source.to_meter(value)
        results: list[ConversionResult] = []
        for unit in self._registry.all_units():
            if unit.name == from_unit:
                continue
            results.append(ConversionResult(unit.name, unit.from_meter(meter_value)))
        return results
