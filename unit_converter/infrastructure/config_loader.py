"""ConfigLoader — JSON/YAML → UnitRegistry 초기화."""

from __future__ import annotations

import json
from pathlib import Path

from unit_converter.domain.ratio_length_unit import RatioLengthUnit
from unit_converter.domain.unit_registry import UnitRegistry
from unit_converter.exceptions import UnitConverterError


class ConfigLoadError(UnitConverterError):
    """설정 파일 로드 실패 (E006)."""


class ConfigLoader:
    """설정 파일에서 단위·비율 로드."""

    def load(self, path: str, registry: UnitRegistry) -> None:
        config_path = Path(path)
        if not config_path.is_file():
            raise ConfigLoadError(f"Config file not found: {path}")

        try:
            units = self._read_units(config_path)
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
            raise ConfigLoadError(f"Failed to load config: {path}") from exc

        for spec in units:
            registry.register(
                RatioLengthUnit(
                    unit_name=spec["name"],
                    from_meter_factor=float(spec["from_meter_factor"]),
                )
            )

    def _read_units(self, path: Path) -> list[dict]:
        text = path.read_text(encoding="utf-8")
        if path.suffix.lower() in {".yaml", ".yml"}:
            return self._parse_yaml_units(text)
        return json.loads(text)["units"]

    def _parse_yaml_units(self, text: str) -> list[dict]:
        """units.yaml 최소 파서 — 외부 의존성 없이 G1 형식만 지원."""
        units: list[dict] = []
        current: dict | None = None
        for raw_line in text.splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#"):
                continue
            if line == "units:":
                continue
            if line.startswith("- name:"):
                if current is not None:
                    units.append(current)
                current = {"name": line.split(":", 1)[1].strip()}
                continue
            if line.startswith("from_meter_factor:") and current is not None:
                current["from_meter_factor"] = line.split(":", 1)[1].strip()
        if current is not None:
            units.append(current)
        return units
