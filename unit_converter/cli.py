"""Boundary — CLI 진입점 (오케스트레이션)."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from unit_converter.app.input_parser import InputParser
from unit_converter.app.output_formatter import FormatError, OutputFormatter
from unit_converter.domain.converter import Converter
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.exceptions import ParseError, UnitConverterError, UnknownUnitError, ValidationError
from unit_converter.infrastructure.config_loader import ConfigLoadError, ConfigLoader

from unit_converter.paths import DEFAULT_UNITS_CONFIG


def _error_message(exc: UnitConverterError) -> str:
    if isinstance(exc, ParseError):
        if "Invalid number" in str(exc):
            return str(exc)
        return "Invalid format. Use unit:value (ex: meter:2.5)"
    if isinstance(exc, UnknownUnitError):
        unit = str(exc).removeprefix("Unknown unit: ")
        return f"Unknown unit: {unit}"
    if isinstance(exc, ValidationError):
        if "Negative" in str(exc):
            return "Negative values are not allowed"
        return "Empty unit or value"
    if isinstance(exc, ConfigLoadError):
        return f"Failed to load config: {exc}"
    if isinstance(exc, FormatError):
        return str(exc)
    return str(exc)


def _build_registry(config_path: Path) -> UnitRegistry:
    registry = UnitRegistry()
    ConfigLoader().load(str(config_path), registry)
    return registry


def run_conversion(
    text: str,
    *,
    config_path: Path | None = None,
    output_format: str = "text",
    registry: UnitRegistry | None = None,
) -> str:
    """순수 오케스트레이션 — 테스트·CLI 공용."""
    active_registry = registry or _build_registry(config_path or DEFAULT_UNITS_CONFIG)
    parser = InputParser(active_registry)
    converter = Converter(active_registry)
    formatter = OutputFormatter()

    unit, value = parser.parse_conversion_input(text)
    results = converter.convert_all(value, unit)
    return formatter.format(value, unit, results, output_format)


def main(argv: list[str] | None = None) -> int:
    """애플리케이션 진입점."""
    parser = argparse.ArgumentParser(description="Unit Converter")
    parser.add_argument(
        "--format",
        choices=["text", "json", "csv", "table"],
        default="text",
        help="Output format",
    )
    parser.add_argument(
        "--config",
        default=str(DEFAULT_UNITS_CONFIG),
        help="Path to units config file",
    )
    parser.add_argument(
        "input",
        nargs="?",
        help="Conversion input (unit:value). Reads stdin if omitted.",
    )
    args = parser.parse_args(argv)

    try:
        input_text = args.input
        if input_text is None:
            input_text = input("Insert value for converting (ex: meter:2.5): ")

        output = run_conversion(
            input_text,
            config_path=Path(args.config),
            output_format=args.format,
        )
        print(output)
        return 0
    except UnitConverterError as exc:
        print(_error_message(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
