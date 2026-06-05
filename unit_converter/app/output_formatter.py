"""OutputFormatter — text / json / csv / table 출력 전략."""

from __future__ import annotations

import csv
import io
import json

from unit_converter.domain.conversion_result import ConversionResult
from unit_converter.exceptions import UnitConverterError


class FormatError(UnitConverterError):
    """출력 포맷 오류 (E007)."""


class OutputFormatter:
    """변환 결과 포맷팅."""

    _SUPPORTED = frozenset({"text", "json", "csv", "table"})

    def format(
        self,
        source_value: float,
        source_unit: str,
        results: list[ConversionResult],
        fmt: str = "text",
    ) -> str:
        if fmt not in self._SUPPORTED:
            raise FormatError(f"Unknown output format: {fmt}")

        if fmt == "json":
            payload = {result.unit: result.value for result in results}
            return json.dumps(payload, indent=2)

        if fmt == "csv":
            buffer = io.StringIO()
            writer = csv.writer(buffer)
            writer.writerow(["unit", "value"])
            for result in results:
                writer.writerow([result.unit, result.value])
            return buffer.getvalue().strip()

        if fmt == "table":
            lines = ["unit | value", "-----|------"]
            for result in results:
                lines.append(f"{result.unit} | {self._display_value(result.value)}")
            return "\n".join(lines)

        lines = [
            f"{source_value} {source_unit} = {self._display_value(result.value)} {result.unit}"
            for result in results
        ]
        return "\n".join(lines)

    @staticmethod
    def _display_value(value: float) -> str:
        rounded = round(value, 1)
        if rounded == int(rounded):
            return str(int(rounded))
        return str(rounded)
