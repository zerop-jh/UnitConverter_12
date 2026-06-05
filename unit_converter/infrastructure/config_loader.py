"""ConfigLoader — JSON/YAML → UnitRegistry 초기화."""


class ConfigLoader:
    """설정 파일에서 단위·비율 로드."""

    def load(self, path: str, registry) -> None:
        ...
