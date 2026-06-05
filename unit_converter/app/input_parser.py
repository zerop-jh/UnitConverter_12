"""InputParser — 입력 문자열 파싱·검증 (SRP: 파싱만)."""

from unit_converter.app.registration_spec import RegistrationSpec
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.exceptions import (
    InvalidNumberError,
    NegativeValueError,
    ParseError,
    ValidationError,
)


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
            raise InvalidNumberError(f"Invalid number: {value_str}") from exc

        if value < 0:
            raise NegativeValueError("Negative values are not allowed")

        if self._registry is not None:
            self._registry.lookup(unit)

        return unit, value

    def parse_registration_input(self, text: str) -> RegistrationSpec:
        """'1 cubit = 0.4572 meter' → RegistrationSpec."""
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
            raise InvalidNumberError(f"Invalid registration numbers: {text}") from exc

        if count <= 0 or ratio <= 0:
            raise ValidationError("Registration values must be positive")

        return RegistrationSpec(
            new_unit=new_unit,
            count=count,
            ratio=ratio,
            base_unit=base_unit,
        )
