"""Track A — CLI (TC-EXT-03, TC-NFR-02)."""

import pytest


pytestmark = pytest.mark.skip(reason="TDD: 미구현")


@pytest.mark.track_a
class TestTCEXT03:
    """EXT-03: --format json / csv / table."""

    def test_output_format_json(self, cli_runner):
        ...

    def test_output_format_csv(self, cli_runner):
        ...

    def test_output_format_table(self, cli_runner):
        ...


@pytest.mark.track_a
class TestTCNFR02:
    """NFR-02: 레이어 분리 통합 검증."""

    def test_cli_orchestrates_layers_without_coupling(self, cli_runner):
        ...
