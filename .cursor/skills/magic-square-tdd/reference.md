# D-* Logic Track · U-* UI Track 테스트 ID

| ID | 요구 | 모듈 | 상태 |
|----|------|------|------|
| D-FR-01 | `meter:2.5` 파싱 | `app/input_parser.py` | **GREEN PASS** |
| D-FR-02 | meter 2.5 → 전 단위 변환 | `domain/converter.py` | **GREEN PASS** |
| D-FR-03 | 미등록 단위 거부 | `app/input_parser.py` + `domain/unit_registry.py` | **GREEN PASS** |
| D-FR-04 | 음수 거부 | `app/input_parser.py` | **GREEN PASS** |
| D-FR-05 | 잘못된 형식 거부 | `app/input_parser.py` | **GREEN PASS** |
| D-NFR-01 | OCP — converter 수정 없이 단위 추가 | `domain/unit_registry.py` | **GREEN PASS** |
| D-EXT-01 | 설정 파일에서 단위 로드 | `infrastructure/config_loader.py` | **GREEN PASS** |
| D-EXT-02 | 동적 등록 후 즉시 변환 | `app/unit_registrar.py` + Parser | **GREEN PASS** |
| D-LOC-01 | `convert_all` — G1 meter→feet 8.2021 | `domain/converter.py` | **GREEN PASS** |
| D-LOC-02 | `convert_all` — G1 meter→yard 2.734025 | `domain/converter.py` | **GREEN PASS** |
| D-LOC-03 | `convert_all` — G1 source unit 제외 (len=2) | `domain/converter.py` | **GREEN PASS** |
| D-SOL-01 | `convert_all` G1 — Golden Master CONV 승인 | `tests/support/approval.py` | **GREEN PASS** |
| U-EXT-03 | `--format` json/csv/table | `cli.py` + `output_formatter.py` | **GREEN PASS** |
| U-NFR-02 | CLI 레이어 오케스트레이션 | `cli.py` | **GREEN PASS** |
| U-EXT-02 | CLI 동적 단위 등록 | `cli.py` + `unit_registrar.py` | **GREEN PASS** |
