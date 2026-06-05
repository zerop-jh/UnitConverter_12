"""OutputFormatter — text / json / csv / table 출력 전략."""

from __future__ import annotations

import csv
import io
import json

from unit_converter.domain.conversion_result import ConversionResult
from unit_converter.exceptions import FormatError

class OutputFormatter:
    """변환 결과 포맷팅."""

    _SUPPORTED = frozenset({"text", "json", "csv", "table"})
    _DISPLAY_FORMATS = frozenset({"text", "csv", "table"})
    _DISPLAY_PRECISION = 1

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
            payload = {
                result.unit: self._value_for_format(result.value, fmt)
                for result in results
            }
            return json.dumps(payload, indent=2)

        if fmt == "csv":
            buffer = io.StringIO()
            writer = csv.writer(buffer)
            writer.writerow(["unit", "value"])
            for result in results:
                writer.writerow([
                    result.unit,
                    self._value_for_format(result.value, fmt),
                ])
            return buffer.getvalue().strip()

        if fmt == "table":
            lines = ["unit | value", "-----|------"]
            for result in results:
                display = self._value_for_format(result.value, fmt)
                lines.append(f"{result.unit} | {display}")
            return "\n".join(lines)

        source_display = self._value_for_format(source_value, fmt)
        lines = [
            f"{source_display} {source_unit} = "
            f"{self._value_for_format(result.value, fmt)} {result.unit}"
            for result in results
        ]
        return "\n".join(lines)

    def _value_for_format(self, value: float, fmt: str) -> float | str:
        if fmt not in self._DISPLAY_FORMATS:
            return value
        return self._display_value(value)

    @staticmethod
    def _display_value(value: float) -> str:
        rounded = round(value, OutputFormatter._DISPLAY_PRECISION)
        if rounded == int(rounded):
            return str(int(rounded))
        return str(rounded)
