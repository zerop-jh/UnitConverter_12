"""공유 pytest fixture — Track A/B 분리."""

from dataclasses import dataclass

import pytest

from unit_converter.domain.converter import Converter
from unit_converter.domain.unit_registry import UnitRegistry

# --- G1 SSOT (README 비즈니스 로직 — conftest 데이터만) ---

METER_TO_FEET = 3.28084
METER_TO_YARD = 1.09361


@dataclass(frozen=True)
class _FixtureLengthUnit:
    """Registry 등록용 최소 LengthUnit (픽스처 데이터, Domain Mock 아님)."""

    unit_name: str
    from_meter_factor: float

    @property
    def name(self) -> str:
        return self.unit_name

    def to_meter(self, value: float) -> float:
        return value / self.from_meter_factor

    def from_meter(self, value: float) -> float:
        return value * self.from_meter_factor


# --- Track B: Domain / Entity ---


@pytest.fixture
def g1_unit_specs() -> list[tuple[str, float]]:
    """G1 단위·meter 기준 from_meter 계수 (README SSOT)."""
    return [
        ("meter", 1.0),
        ("feet", METER_TO_FEET),
        ("yard", METER_TO_YARD),
    ]


@pytest.fixture
def g1_from_value() -> float:
    return 2.5


@pytest.fixture
def g1_from_unit() -> str:
    return "meter"


@pytest.fixture
def g1_expected_feet() -> float:
    return 2.5 * METER_TO_FEET


@pytest.fixture
def g1_expected_yard() -> float:
    return 2.5 * METER_TO_YARD


@pytest.fixture
def registry_g1(g1_unit_specs: list[tuple[str, float]]) -> UnitRegistry:
    """G1 — meter/feet/yard 등록 Registry (실객체)."""
    registry = UnitRegistry()
    for name, factor in g1_unit_specs:
        registry.register(_FixtureLengthUnit(name, factor))
    return registry


@pytest.fixture
def converter_g1(registry_g1: UnitRegistry) -> Converter:
    """G1 — Converter(registry_g1) 실객체."""
    return Converter(registry_g1)


@pytest.fixture
def registry():
    """UnitRegistry fixture."""
    ...


@pytest.fixture
def converter(registry):
    """Converter fixture."""
    ...


@pytest.fixture
def parser():
    """InputParser fixture."""
    ...


# --- Track A: Boundary ---


@pytest.fixture
def cli_runner():
    """CLI 실행 fixture (subprocess / capsyst)."""
    ...
