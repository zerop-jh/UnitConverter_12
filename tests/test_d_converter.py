"""D-FR-02, D-NFR-01 — Converter."""

import pytest

from unit_converter.domain.conversion_result import results_to_dict
from unit_converter.domain.ratio_length_unit import RatioLengthUnit

pytestmark = pytest.mark.logic


class TestDFr02:
    """FR-02: meter 기준 전 단위 변환."""

    def test_convert_meter_to_all_units(self, converter):
        results = results_to_dict(converter.convert_all(2.5, "meter"))
        assert results["feet"] == pytest.approx(8.2021)
        assert results["yard"] == pytest.approx(2.734025)


class TestDNfr01:
    """NFR-01: OCP — converter 수정 없이 단위 추가."""

    def test_add_unit_without_modifying_converter(self, registry, converter):
        registry.register(RatioLengthUnit(unit_name="inch", from_meter_factor=39.3701))
        results = results_to_dict(converter.convert_all(1.0, "meter"))
        assert "inch" in results
        assert results["inch"] == pytest.approx(39.3701)
