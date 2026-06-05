"""Track B — InputParser (TC-FR-01, TC-FR-03~05)."""

import pytest


pytestmark = pytest.mark.skip(reason="TDD: 미구현")


@pytest.mark.track_b
class TestTCFR01:
    """FR-01: 'meter:2.5' 파싱."""

    def test_parse_valid_conversion_input(self, parser):
        ...


@pytest.mark.track_b
class TestTCFR03:
    """FR-03: 미등록 단위."""

    def test_unknown_unit_raises(self, parser):
        ...


@pytest.mark.track_b
class TestTCFR04:
    """FR-04: 음수 거부."""

    def test_negative_value_rejected(self, parser):
        ...


@pytest.mark.track_b
class TestTCFR05:
    """FR-05: 잘못된 형식."""

    def test_invalid_format_rejected(self, parser):
        ...
