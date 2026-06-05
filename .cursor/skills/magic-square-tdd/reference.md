# D-* Logic Track 테스트 ID

| ID | 요구 | 모듈 |
|----|------|------|
| D-FR-01 | `meter:2.5` 파싱 | `app/input_parser.py` |
| D-FR-02 | meter 2.5 → 전 단위 변환 | `domain/converter.py` |
| D-FR-03 | 미등록 단위 거부 | `app/input_parser.py` + `domain/unit_registry.py` |
| D-FR-04 | 음수 거부 | `app/input_parser.py` |
| D-FR-05 | 잘못된 형식 거부 | `app/input_parser.py` |
| D-NFR-01 | OCP — converter 수정 없이 단위 추가 | `domain/unit_registry.py` |
| D-EXT-01 | 설정 파일에서 단위 로드 | `infrastructure/config_loader.py` |
| D-EXT-02 | 동적 등록 후 즉시 변환 | `app/input_parser.py` + `domain/unit_registry.py` |
| D-LOC-01 | `convert_all` — G1 meter→feet 8.2021 | `domain/converter.py` · **GREEN PASS** |
| D-LOC-02 | `convert_all` — G1 meter→yard 2.734025 | `domain/converter.py` · **GREEN PASS** |
| D-LOC-03 | `convert_all` — G1 source unit 제외 (len=2) | `domain/converter.py` · **GREEN PASS** |
| D-SOL-01 | `convert_all` G1 — Golden Master CONV 승인 | `tests/_approval.py` · **GREEN PASS** |
