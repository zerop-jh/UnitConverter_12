"""D-FR-01, D-FR-03~05 — InputParser."""

import pytest

from unit_converter.exceptions import InvalidNumberError, ParseError, UnknownUnitError, ValidationError

pytestmark = pytest.mark.logic


class TestDFr01:
    """FR-01: 'meter:2.5' 파싱."""

    def test_parse_valid_conversion_input(self, parser):
        unit, value = parser.parse_conversion_input("meter:2.5")
        assert unit == "meter"
        assert value == 2.5


class TestDFr03:
    """FR-03: 미등록 단위."""

    def test_unknown_unit_raises(self, parser):
        with pytest.raises(UnknownUnitError, match="Unknown unit: cubit"):
            parser.parse_conversion_input("cubit:1")


class TestDFr04:
    """FR-04: 음수 거부."""

    def test_negative_value_rejected(self, parser):
        with pytest.raises(ValidationError, match="Negative"):
            parser.parse_conversion_input("meter:-1")


class TestDFr05:
    """FR-05: 잘못된 형식."""

    def test_invalid_format_rejected(self, parser):
        with pytest.raises(ParseError, match="Invalid format"):
            parser.parse_conversion_input("meter")

    def test_invalid_number_rejected(self, parser):
        with pytest.raises(InvalidNumberError, match="Invalid number"):
            parser.parse_conversion_input("meter:abc")
