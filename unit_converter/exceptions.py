"""도메인·앱 공통 예외."""


class UnitConverterError(Exception):
    """기본 예외."""


class ParseError(UnitConverterError):
    """입력 파싱 실패."""


class UnknownUnitError(UnitConverterError):
    """미등록 단위."""


class ValidationError(UnitConverterError):
    """입력값 검증 실패."""
