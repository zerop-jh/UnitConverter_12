"""U-EXT-03, U-NFR-02, U-EXT-02 — CLI Boundary."""

import json

import pytest

pytestmark = pytest.mark.ui


class TestUExt03:
    """EXT-03: --format json / csv / table."""

    def test_output_format_json(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "--format", "json", "meter:2.5"],
        )
        assert code == 0
        payload = json.loads(out)
        assert payload["feet"] == pytest.approx(8.2021)
        assert payload["yard"] == pytest.approx(2.734025)

    def test_output_format_csv(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "--format", "csv", "meter:2.5"],
        )
        assert code == 0
        assert "unit,value" in out
        assert "feet,8.2" in out

    def test_output_format_table(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "--format", "table", "meter:2.5"],
        )
        assert code == 0
        assert "feet | 8.2" in out
        assert "yard | 2.7" in out


class TestUExt02:
    """EXT-02: CLI 동적 단위 등록."""

    def test_cli_registers_unit(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "1 cubit = 0.4572 meter"],
        )
        assert code == 0
        assert out == "Registered: cubit"


class TestUNfr02:
    """NFR-02: 레이어 분리 통합 검증."""

    def test_cli_orchestrates_layers_without_coupling(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "meter:2.5"],
        )
        assert code == 0
        assert "2.5 meter = 8.2 feet" in out
        assert "2.5 meter = 2.7 yard" in out

    def test_cli_rejects_invalid_format(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "invalid"],
        )
        assert code == 1
        assert out.startswith("ERROR: E001")

    def test_cli_rejects_unknown_unit(self, cli_runner, config_path):
        code, out, _ = cli_runner(
            ["--config", str(config_path), "cubit:1"],
        )
        assert code == 1
        assert out.startswith("ERROR: E003")
