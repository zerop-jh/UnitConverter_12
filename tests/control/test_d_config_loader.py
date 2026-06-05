"""D-EXT-01, D-EXT-02 — ConfigLoader · UnitRegistrar."""

import pytest

from unit_converter.domain.conversion_result import results_to_dict
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.infrastructure.config_loader import ConfigLoader

pytestmark = pytest.mark.logic


class TestDExt01:
    """EXT-01: 설정 파일에서 단위 로드."""

    def test_load_units_from_config(self, config_path):
        registry = UnitRegistry()
        ConfigLoader().load(str(config_path), registry)
        names = {unit.name for unit in registry.all_units()}
        assert names == {"meter", "feet", "yard"}


class TestDExt02:
    """EXT-02: 동적 단위 등록 후 즉시 변환."""

    def test_dynamic_registration_enables_conversion(
        self, registry, converter, parser, registrar
    ):
        spec = parser.parse_registration_input("1 cubit = 0.4572 meter")
        registrar.apply(registry, spec)
        results = results_to_dict(converter.convert_all(1.0, "cubit"))
        assert "feet" in results
        assert results["feet"] == pytest.approx(0.4572 * 3.28084)
