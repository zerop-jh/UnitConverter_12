"""D-SOL-01 — convert_all G1 승인 출력 (FR-SOL-01) + Golden Master."""

import sys
from pathlib import Path

import pytest

_TESTS_ROOT = Path(__file__).resolve().parents[1]
if str(_TESTS_ROOT) not in sys.path:
    sys.path.insert(0, str(_TESTS_ROOT))

from _approval import assert_matches_golden, format_convert_all_for_golden

_GOLDEN_D_SOL_01_G1_STEP_A = "d_sol_01_g1_step_a.approved.txt"

pytestmark = pytest.mark.logic


def test_d_sol_01_step_a_success(
    converter_g1,
    g1_from_value,
    g1_from_unit,
) -> None:
    # Given: G1 — Registry meter/feet/yard, value=2.5, from_unit=meter
    # When: converter_g1.convert_all(g1_from_value, g1_from_unit) 호출
    # Then: CONV 승인 포맷 — Golden Master
    results = dict(converter_g1.convert_all(g1_from_value, g1_from_unit))
    rendered = format_convert_all_for_golden(g1_from_value, g1_from_unit, results)
    assert_matches_golden(rendered, _GOLDEN_D_SOL_01_G1_STEP_A)
