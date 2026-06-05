"""InputParser — 입력 문자열 파싱·검증."""

from unit_converter.domain.ratio_length_unit import RatioLengthUnit
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.exceptions import ParseError, ValidationError


class InputParser:
    """'meter:2.5', '1 cubit = 0.4572 meter' 등 파싱."""

    def __init__(self, registry: UnitRegistry | None = None) -> None:
        self._registry = registry

    def parse_conversion_input(self, text: str) -> tuple[str, float]:
        stripped = text.strip()
        if ":" not in stripped:
            raise ParseError("Invalid format. Use unit:value (ex: meter:2.5)")

        unit, value_str = stripped.split(":", 1)
        unit = unit.strip()
        value_str = value_str.strip()

        if not unit or not value_str:
            raise ValidationError("Empty unit or value")

        try:
            value = float(value_str)
        except ValueError as exc:
            raise ParseError(f"Invalid number: {value_str}") from exc

        if value < 0:
            raise ValidationError("Negative values are not allowed")

        if self._registry is not None:
            self._registry.lookup(unit)

        return unit, value

    def parse_registration_input(self, text: str) -> tuple[str, float, str]:
        """'1 cubit = 0.4572 meter' → (cubit, 0.4572, meter)."""
        stripped = text.strip()
        if "=" not in stripped:
            raise ParseError("Invalid registration format. Use: 1 unit = ratio base")

        left, right = stripped.split("=", 1)
        left = left.strip()
        right = right.strip()

        left_parts = left.split()
        right_parts = right.split()
        if len(left_parts) != 2 or len(right_parts) != 2:
            raise ParseError("Invalid registration format. Use: 1 unit = ratio base")

        try:
            count = float(left_parts[0])
            new_unit = left_parts[1]
            ratio = float(right_parts[0])
            base_unit = right_parts[1]
        except ValueError as exc:
            raise ParseError(f"Invalid registration numbers: {text}") from exc

        if count <= 0 or ratio <= 0:
            raise ValidationError("Registration values must be positive")

        if self._registry is not None:
            base = self._registry.lookup(base_unit)
            meters_per_new_unit = base.to_meter(ratio) / count
            from_meter_factor = 1.0 / meters_per_new_unit
            self._registry.register(
                RatioLengthUnit(unit_name=new_unit, from_meter_factor=from_meter_factor)
            )

        return new_unit, ratio, base_unit
