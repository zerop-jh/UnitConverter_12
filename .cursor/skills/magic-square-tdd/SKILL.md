---
name: magic-square-tdd
description: >-
  MagicSquare_1004 Dual-Track TDD·ECB 개발 시 Agent가 따를 절차.
  Unit Converter 구현·리팩토링·TC 작성·pytest 실행 시 사용.
  TDD, RED/GREEN/REFACTOR, Logic/UI Track, ECB, D-*/U-* ID 언급 시 적용.
---

# Magic Square TDD (Dual-Track · ECB)

프로젝트 규칙은 `.cursorrules`를 따른다. D-* ID 목록은 [reference.md](reference.md).

## Skill 활성화 조건

다음 중 **하나라도** 해당하면 이 Skill을 적용한다.

- UnitConverter_12 기능·TC·리팩토링을 TDD로 진행할 때
- 사용자가 `TDD`, `RED`, `GREEN`, `REFACTOR`, `Dual-Track`, `ECB`를 언급할 때
- `D-*` / `U-*` 테스트 ID, `test_d_*` / `test_u_*` 파일 작업 시
- `pytest -m logic` / `pytest -m ui` 실행·해석이 필요할 때

비활성: 문서만 작성, README 수정, git 작업(사용자 미요청), Harness 골격만 만드는 요청.

## 응답 헤더 (매 턴 필수)

```
Phase: RED | GREEN | REFACTOR
Layer: Boundary | Control | Entity | Infrastructure
Track: D-<ID> | U-<ID>
```

---

## Phase: RED (5~7단계)

1. **요구 ID 확인** — `Report/` FR/NFR/EXT와 D-*/U-* 매핑 확인 ([reference.md](reference.md)).
2. **Track 결정** — Logic → `test_d_*.py` + `@pytest.mark.logic` / UI → `test_u_*.py` + `@pytest.mark.ui`.
3. **레이어 결정** — 테스트가 검증할 최하위 레이어(Entity 우선, Control은 파싱·포맷).
4. **실패 테스트 작성** — assert는 요구 Then을 정확히 반영. `skip`·`xfail`·`pass`·`...` **금지**.
5. **RED 실행** — Logic: `pytest tests/test_d_<모듈>.py -k <D-ID> -x` / UI: `pytest tests/test_u_<모듈>.py -k <U-ID> -x`.
6. **실패 확인** — 실패 원인이 **미구현**인지 기록. assert 완화로 통과시키지 않는다.
7. **선언** — 헤더에 `Phase: RED`와 대상 TC ID를 명시하고 다음 GREEN 대상 모듈을 적는다.

## Phase: GREEN (5~7단계)

1. **최소 범위 식별** — RED를 통과시키는 데 필요한 파일·함수만 목록화.
2. **레이어 준수** — Entity는 E001~E005 미처리, 상위 import 금지 (.cursorrules).
3. **최소 구현** — 테스트 통과에 필요한 코드만 추가. 요청 밖 리팩토링 금지.
4. **GREEN 실행** — 대상 TC: `pytest -k <ID> -x` → 해당 Track 파일: `pytest tests/test_d_*.py -x` 또는 `test_u_*.py -x`.
5. **통과 확인** — 1건 GREEN 후 전체 Logic/UI 스위트 회귀 (아래 Test Loop 참고).
6. **오류 매핑** — E001~E007는 Boundary가 사용자 메시지로 변환. Control에서 검증·예외 발생, Entity는 E001~E005 금지.
7. **선언** — 헤더에 `Phase: GREEN`, 통과 TC, 잔여 RED 목록을 적는다.

## Phase: REFACTOR (5~7단계)

1. **GREEN 고정** — 리팩토링 전 대상 스위트 전부 통과 상태 확인.
2. **냄새 식별** — 중복·매직 넘버·레이어 침범·SRP 위반만 목록화.
3. **구조 개선** — 동작 불변. 테스트 삭제·assert 완화 금지.
4. **ECB 검증** — `entity` → 상위 import 없음, 의존 방향 Boundary→Control→Entity 유지.
5. **REFACTOR 실행** — `pytest -m logic` (Entity/Control 변경) 또는 `pytest -m ui` (Boundary 변경).
6. **전체 회귀** — `pytest` 전체 실행으로 Track 간 간섭 확인.
7. **선언** — 헤더에 `Phase: REFACTOR`, 변경 요약, 유지된 GREEN TC를 적는다.

---

## Logic Track vs UI Track

| 항목 | Logic Track (D-*) | UI Track (U-*) |
|------|-------------------|----------------|
| 범위 | Entity (`domain/`), Control (`app/`) | Boundary (`cli.py`) |
| 파일 | `tests/test_d_*.py` | `tests/test_u_*.py` |
| 마커 | `@pytest.mark.logic` | `@pytest.mark.ui` |
| I/O | 없음 (순수 호출) | stdin/stdout, CLI 인자 |
| Mock | **Domain Mock 금지** — 실제 Registry·Converter·Parser | **I/O Mock 허용** — capsys, subprocess, tmp_path |
| 담당 ID | D-FR-*, D-NFR-01, D-EXT-01~02 | U-EXT-03, U-NFR-02 |
| 우선순위 | **먼저** (Track B) | Logic GREEN 후 (Track A) |

---

## ECB · Mock · 오류 코드

### ECB 의존

```text
Boundary (cli.py)
    → Control (app/)
        → Entity (domain/)
Infrastructure (config_loader) → Entity 채움; Boundary가 오케스트레이션
```

- **금지**: Entity → Control / Boundary / Infrastructure import
- **금지**: Entity에서 E001~E005 raise / catch / 메시지 변환
- **허용**: Control에서 입력 검증 후 도메인 예외를 E001~E005로 매핑
- **허용**: Boundary에서 E001~E007 전부 사용자-facing 출력

### Mock 규칙

| 대상 | Logic Track | UI Track |
|------|-------------|----------|
| Registry, Converter, Parser | **금지** (실객체) | 실객체 조립 허용 |
| stdin / stdout / subprocess | 해당 없음 | **허용** |
| 설정 파일 (`tmp_path`) | 실제 파일 I/O 허용 | **허용** |
| `unittest.mock.patch` on domain | **금지** | Boundary 경계만 허용 |

### E001~E007 (Boundary 최종 출력)

| 코드 | 의미 | Entity 처리 |
|------|------|-------------|
| E001 | 형식 오류 | **금지** |
| E002 | 숫자 변환 실패 | **금지** |
| E003 | 미등록 단위 | **금지** |
| E004 | 음수 | **금지** |
| E005 | 빈 단위·값 | **금지** |
| E006 | 설정 로드 실패 | **금지** (Infrastructure→Boundary) |
| E007 | 출력 포맷 오류 | **금지** (Control→Boundary) |

---

## Test / Review Loop

| 시점 | 명령 | 기대 |
|------|------|------|
| RED 직후 | `pytest -k <D-ID\|U-ID> -x` | **FAIL** (미구현) |
| GREEN 직후 | `pytest -k <ID> -x` | **PASS** |
| Entity/Control 변경 | `pytest -m logic` | 전 Logic PASS |
| Boundary 변경 | `pytest -m ui` | 전 UI PASS |
| REFACTOR 후 | `pytest` | 전체 PASS |
| PR/완료 전 | `pytest -ra` | skip=0, xfail=0 |

**금지**: RED를 skip/xfail로 숨기기, GREEN 후 Logic/UI 회귀 생략.

### 권장 구현 순서 (Logic → UI)

1. `D-FR-02` + `D-NFR-01` (Entity 골격)
2. `D-FR-01`, `D-FR-03`~`D-FR-05` (Control 파싱)
3. `D-EXT-01` → `D-EXT-02`
4. `U-EXT-03`, `U-NFR-02` (Boundary)

---

## 완료 보고 항목

작업 종료 시 아래를 한국어로 보고한다.

- [ ] **Phase** — 마지막 완료 단계 (RED/GREEN/REFACTOR)
- [ ] **Track / TC** — 처리한 D-*/U-* ID 목록
- [ ] **pytest 결과** — 실행 명령 + passed / failed / skipped 수
- [ ] **레이어** — 변경 파일과 ECB 준수 여부
- [ ] **오류** — 추가·매핑한 E00x (Entity E001~E005 미사용 확인)
- [ ] **잔여 RED** — 다음에 작성할 TC ID
- [ ] **git** — commit 여부 (사용자 요청 시에만 수행했는지)

---

## 추가 자료

- D-* 테스트 ID: [reference.md](reference.md)
- 프로젝트 규칙: `.cursorrules`
- 요구 추적: `Report/01. Unit Converter 분석 및 설계 보고서.md`
