"""RegistrationSpec — 동적 단위 등록 DTO."""

from dataclasses import dataclass


@dataclass(frozen=True)
class RegistrationSpec:
    """'1 cubit = 0.4572 meter' 파싱 결과."""

    new_unit: str
    count: float
    ratio: float
    base_unit: str
