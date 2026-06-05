"""UnitRegistrar — Registry에 단위 등록 (SRP: 등록만)."""

from unit_converter.app.registration_spec import RegistrationSpec
from unit_converter.domain.ratio_length_unit import RatioLengthUnit
from unit_converter.domain.unit_registry import UnitRegistry


class UnitRegistrar:
    """RegistrationSpec을 Registry에 반영."""

    def apply(self, registry: UnitRegistry, spec: RegistrationSpec) -> None:
        base = registry.lookup(spec.base_unit)
        meters_per_unit = base.to_meter(spec.ratio) / spec.count
        registry.register(
            RatioLengthUnit.from_meters_per_unit(spec.new_unit, meters_per_unit)
        )
