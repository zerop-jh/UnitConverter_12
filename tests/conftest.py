"""공유 pytest fixture — Logic/UI Track."""

import pytest

from unit_converter.app.input_parser import InputParser
from unit_converter.app.unit_registrar import UnitRegistrar
from unit_converter.domain.converter import Converter
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.infrastructure.config_loader import ConfigLoader
from unit_converter.paths import DEFAULT_UNITS_CONFIG


def _load_registry_from_config(path=DEFAULT_UNITS_CONFIG) -> UnitRegistry:
    registry = UnitRegistry()
    ConfigLoader().load(str(path), registry)
    return registry


@pytest.fixture
def g1_from_value() -> float:
    return 2.5


@pytest.fixture
def g1_from_unit() -> str:
    return "meter"


@pytest.fixture
def registry() -> UnitRegistry:
    """G1 UnitRegistry — config/units.yaml SSOT."""
    return _load_registry_from_config()


@pytest.fixture
def registry_g1(registry: UnitRegistry) -> UnitRegistry:
    """G1 registry alias (entity TC 호환)."""
    return registry


@pytest.fixture
def converter(registry: UnitRegistry) -> Converter:
    """Converter(registry) 실객체."""
    return Converter(registry)


@pytest.fixture
def converter_g1(converter: Converter) -> Converter:
    """G1 converter alias (entity TC 호환)."""
    return converter


@pytest.fixture
def g1_expected_feet(g1_from_value: float, registry: UnitRegistry) -> float:
    return g1_from_value * registry.lookup("feet").from_meter_factor


@pytest.fixture
def g1_expected_yard(g1_from_value: float, registry: UnitRegistry) -> float:
    return g1_from_value * registry.lookup("yard").from_meter_factor


@pytest.fixture
def parser(registry: UnitRegistry) -> InputParser:
    """InputParser(registry) 실객체."""
    return InputParser(registry)


@pytest.fixture
def registrar() -> UnitRegistrar:
    """UnitRegistrar 실객체."""
    return UnitRegistrar()


@pytest.fixture
def config_path(tmp_path):
    """G1 units.yaml 임시 설정 — 프로젝트 SSOT 복사."""
    path = tmp_path / "units.yaml"
    path.write_text(DEFAULT_UNITS_CONFIG.read_text(encoding="utf-8"), encoding="utf-8")
    return path


@pytest.fixture
def cli_runner(capsys):
    """CLI 실행 fixture — main() 호출 + stdout 캡처."""

    def _run(args=None, stdin=None):
        from unit_converter.cli import main

        if stdin is not None:
            import builtins

            original_input = builtins.input
            builtins.input = lambda _prompt="": stdin
            try:
                exit_code = main(args)
            finally:
                builtins.input = original_input
        else:
            exit_code = main(args)

        captured = capsys.readouterr()
        return exit_code, captured.out.strip(), captured.err.strip()

    return _run
