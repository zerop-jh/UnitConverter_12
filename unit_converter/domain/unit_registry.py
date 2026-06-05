"""UnitRegistry — 단위 등록·조회 (OCP 핵심)."""


class UnitRegistry:
    """등록된 LengthUnit 조회."""

    def __init__(self) -> None:
        self._units: dict[str, object] = {}

    def register(self, unit) -> None:
        self._units[unit.name] = unit

    def lookup(self, name: str):
        return self._units[name]

    def all_units(self):
        return list(self._units.values())
