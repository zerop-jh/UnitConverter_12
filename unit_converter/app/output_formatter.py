"""OutputFormatter — text / json / csv / table 출력 전략."""


class OutputFormatter:
    """변환 결과 포맷팅."""

    def format(self, results, fmt: str) -> str:
        ...
