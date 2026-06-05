"""UnitRegistry — 단위 등록·조회 (OCP 핵심)."""


class UnitRegistry:
    """등록된 LengthUnit 조회."""

    def register(self, unit) -> None:
        ...

    def lookup(self, name: str):
        ...

    def all_units(self):
        ...
