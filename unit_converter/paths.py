"""프로젝트 경로 상수."""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_UNITS_CONFIG = PROJECT_ROOT / "config" / "units.yaml"
