"""도메인·앱 공통 예외 — E001~E007."""


class UnitConverterError(Exception):
    """기본 예외."""

    error_code: str = "E000"

    def format_for_boundary(self) -> str:
        return f"ERROR: {self.error_code} {self}"


class ParseError(UnitConverterError):
    """E001 — 잘못된 입력 형식."""

    error_code = "E001"


class InvalidNumberError(ParseError):
    """E002 — 숫자 변환 실패."""

    error_code = "E002"


class UnknownUnitError(UnitConverterError):
    """E003 — 미등록 단위."""

    error_code = "E003"


class ValidationError(UnitConverterError):
    """E005 — 빈 단위·값 (기본 검증)."""

    error_code = "E005"


class NegativeValueError(ValidationError):
    """E004 — 음수 값."""

    error_code = "E004"


class ConfigLoadError(UnitConverterError):
    """E006 — 설정 파일 로드 실패."""

    error_code = "E006"


class FormatError(UnitConverterError):
    """E007 — 출력 포맷 오류."""

    error_code = "E007"


def format_error(exc: UnitConverterError) -> str:
    """Boundary 사용자-facing 오류 한 줄."""
    return exc.format_for_boundary()
