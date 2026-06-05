"""Converter — meter 기준 변환 (SRP: 변환만)."""


class Converter:
    """Registry 기반 단위 변환."""

    def __init__(self, registry) -> None:
        self._registry = registry

    def convert_all(self, value: float, from_unit: str):
        source = self._registry.lookup(from_unit)
        meter_value = source.to_meter(value)
        results = []
        for unit in self._registry.all_units():
            if unit.name == from_unit:
                continue
            results.append((unit.name, unit.from_meter(meter_value)))
        return results
