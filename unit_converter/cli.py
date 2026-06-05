"""Boundary — CLI 진입점 (오케스트레이션)."""

from __future__ import annotations

import argparse
from pathlib import Path

from unit_converter.app.input_parser import InputParser
from unit_converter.app.output_formatter import OutputFormatter
from unit_converter.app.unit_registrar import UnitRegistrar
from unit_converter.domain.converter import Converter
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.exceptions import UnitConverterError, format_error
from unit_converter.infrastructure.config_loader import ConfigLoader
from unit_converter.paths import DEFAULT_UNITS_CONFIG


def _build_registry(config_path: Path) -> UnitRegistry:
    registry = UnitRegistry()
    ConfigLoader().load(str(config_path), registry)
    return registry


def _is_registration_input(text: str) -> bool:
    """'1 cubit = 0.4572 meter' 형식 감지."""
    stripped = text.strip()
    return "=" in stripped and ":" not in stripped


def run_registration(
    text: str,
    *,
    config_path: Path | None = None,
    registry: UnitRegistry | None = None,
) -> str:
    """동적 단위 등록 — EXT-02."""
    active_registry = registry or _build_registry(config_path or DEFAULT_UNITS_CONFIG)
    spec = InputParser().parse_registration_input(text)
    UnitRegistrar().apply(active_registry, spec)
    return f"Registered: {spec.new_unit}"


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


def run(
    text: str,
    *,
    config_path: Path | None = None,
    output_format: str = "text",
    registry: UnitRegistry | None = None,
) -> str:
    """등록·변환 자동 분기."""
    if _is_registration_input(text):
        return run_registration(text, config_path=config_path, registry=registry)
    return run_conversion(
        text,
        config_path=config_path,
        output_format=output_format,
        registry=registry,
    )


def main(argv: list[str] | None = None) -> int:
    """애플리케이션 진입점."""
    arg_parser = argparse.ArgumentParser(description="Unit Converter")
    arg_parser.add_argument(
        "--format",
        choices=["text", "json", "csv", "table"],
        default="text",
        help="Output format",
    )
    arg_parser.add_argument(
        "--config",
        default=str(DEFAULT_UNITS_CONFIG),
        help="Path to units config file",
    )
    arg_parser.add_argument(
        "input",
        nargs="?",
        help="Conversion (unit:value) or registration (1 unit = ratio base). Reads stdin if omitted.",
    )
    args = arg_parser.parse_args(argv)

    try:
        input_text = args.input
        if input_text is None:
            input_text = input("Insert value for converting (ex: meter:2.5): ")

        output = run(
            input_text,
            config_path=Path(args.config),
            output_format=args.format,
        )
        print(output)
        return 0
    except UnitConverterError as exc:
        print(format_error(exc))
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
