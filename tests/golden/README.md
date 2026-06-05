# Golden Master — Logic Track 기준선

GREEN PASS 직후 **승인된 입·출력** 스냅샷. REFACTOR·회귀 시 동일 기대값을 유지한다.

| 파일 | Test ID | 내용 |
|------|---------|------|
| `d_loc_01_g1_baseline.json` | D-LOC-01~03 | G1 `convert_all(2.5, "meter")` → feet/yard, meter 제외 |

pytest assert SSOT는 `tests/entity/test_d_*.py`이며, 본 JSON은 Golden Master 기준선 문서다.
