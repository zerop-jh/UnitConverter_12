"""Track B — Converter (TC-FR-02, TC-NFR-01)."""

import pytest


pytestmark = pytest.mark.skip(reason="TDD: 미구현")


@pytest.mark.track_b
class TestTCFR02:
    """FR-02: meter 기준 전 단위 변환."""

    def test_convert_meter_to_all_units(self, converter):
        ...


@pytest.mark.track_b
class TestTCNFR01:
    """NFR-01: OCP — converter 수정 없이 단위 추가."""

    def test_add_unit_without_modifying_converter(self, registry, converter):
        ...
