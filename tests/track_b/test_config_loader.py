"""Track B — ConfigLoader (TC-EXT-01, TC-EXT-02)."""

import pytest


pytestmark = pytest.mark.skip(reason="TDD: 미구현")


@pytest.mark.track_b
class TestTCEXT01:
    """EXT-01: 설정 파일에서 단위 로드."""

    def test_load_units_from_config(self, registry):
        ...


@pytest.mark.track_b
class TestTCEXT02:
    """EXT-02: 동적 단위 등록 후 즉시 변환."""

    def test_dynamic_registration_enables_conversion(self, registry, converter, parser):
        ...
