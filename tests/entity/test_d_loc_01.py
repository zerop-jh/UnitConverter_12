"""D-LOC-01~03 — Converter.convert_all meter SSOT (FR-LOC-01)."""

import pytest

pytestmark = pytest.mark.logic


def test_d_loc_01_convert_all_feet_from_meter_g1(
    converter_g1,
    g1_from_value,
    g1_from_unit,
    g1_expected_feet,
) -> None:
    # Given: G1 — Registry meter/feet/yard, value=2.5, from_unit=meter
    # When: converter_g1.convert_all(g1_from_value, g1_from_unit) 호출
    results = converter_g1.convert_all(g1_from_value, g1_from_unit)
    # Then: feet 항목 값 8.2021
    feet_by_name = dict(results)
    assert feet_by_name["feet"] == g1_expected_feet


def test_d_loc_02_convert_all_yard_from_meter_g1(
    converter_g1,
    g1_from_value,
    g1_from_unit,
    g1_expected_yard,
) -> None:
    # Given: G1 — Registry meter/feet/yard, value=2.5, from_unit=meter
    # When: converter_g1.convert_all(g1_from_value, g1_from_unit) 호출
    results = converter_g1.convert_all(g1_from_value, g1_from_unit)
    # Then: yard 항목 값 2.734025
    yard_by_name = dict(results)
    assert yard_by_name["yard"] == g1_expected_yard


def test_d_loc_03_convert_all_excludes_source_unit_g1(
    converter_g1,
    g1_from_value,
    g1_from_unit,
) -> None:
    # Given: G1 — Registry meter/feet/yard, value=2.5, from_unit=meter
    # When: converter_g1.convert_all(g1_from_value, g1_from_unit) 호출
    results = converter_g1.convert_all(g1_from_value, g1_from_unit)
    # Then: 반환 2건, meter 항목 미포함
    assert len(results) == 2
    unit_names = [name for name, _ in results]
    assert "meter" not in unit_names
