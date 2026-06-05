"""UnitRegistry — 단위 등록·조회 (OCP 핵심)."""

from unit_converter.domain.length_unit import LengthUnit
from unit_converter.exceptions import UnknownUnitError


class UnitRegistry:
    """등록된 LengthUnit 조회."""

    def __init__(self) -> None:
        self._units: dict[str, LengthUnit] = {}

    def register(self, unit: LengthUnit) -> None:
        self._units[unit.name] = unit

    def lookup(self, name: str) -> LengthUnit:
        try:
            return self._units[name]
        except KeyError as exc:
            raise UnknownUnitError(f"Unknown unit: {name}") from exc

    def all_units(self) -> list[LengthUnit]:
        return list(self._units.values())
