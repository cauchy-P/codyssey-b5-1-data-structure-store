# 명세 필수 요구 대조표

출처: `미션 명세.md`. 행의 숫자는 해당 명세 파일의 줄 번호이며, 같은 요구가 결과물·기능 설명에서 반복되는 경우 더 상세한 기능 행으로 연결한다. 각 행은 명세의 개별 필수 요구를 다룬다.

상태: **통과**는 열거한 실제 테스트 또는 소스 검토 범위에서 확인했다는 뜻이며 모든 입력이나 환경에 대한 보증은 아니다. **미확인**은 확인에 필요한 근거가 아직 부족하다. 학습자의 설명 능력은 실제 평가 전까지 미확인이다. 테스트 이름은 `tests/test_main.py`, 결과는 `logs/test-results.log`를 참조한다.

| 명세 줄 | 개별 요구 | 검증 방법 | 실제 증거 | 상태 |
|---:|---|---|---|---|
| 24 | CLI 기반 Mini Redis 결과물 | REPL 실행 | logs/evaluation-demo.log | 통과 |
| 51 | 해시 함수와 체이닝 설명 | 학습자 동료 평가 | lecture.md; study-guide.md (학습자 확인 대기) | 미확인 |
| 52 | 해시맵과 연결 리스트로 O(1) LRU 설명 | 학습자 동료 평가 | lecture.md; study-guide.md (학습자 확인 대기) | 미확인 |
| 53 | 힙의 TTL 적합성 설명 | 학습자 동료 평가 | lecture.md; study-guide.md (학습자 확인 대기) | 미확인 |
| 54 | used_memory 포함 LRU 제거 흐름 설명 | 학습자 동료 평가 | lecture.md; study-guide.md (학습자 확인 대기) | 미확인 |
| 64 | 노드 prev, next, data 필드 | 소스 및 노드 연결 검사 | linked_list.py; test_list_all_operations | 통과 |
| 65 | 연결 리스트 6개 필수 메서드 | 각 연산 테스트 | test_list_all_operations; test_structures | 통과 |
| 66 | 리스트 삽입·삭제·이동 O(1) | 포인터 갱신 소스 검토 | linked_list.py | 통과 |
| 69 | 해시맵 put/get/remove/contains/keys/size | 메서드 및 조회·삭제 시험 | hash_map.py; test_structures; test_basic_and_memory | 통과 |
| 70 | 해시 함수 직접 설계 | 소스 검토 | hash_map.py:_index | 통과 |
| 71 | 체이닝 충돌 해결 | 충돌 입력 삽입·삭제 | test_collision_and_threshold | 통과 |
| 72 | 로드 팩터 0.75 초과 시 두 배 확장 | 경계 및 초과 테스트 | test_collision_and_threshold | 통과 |
| 75 | 힙 push/pop/peek/size | 각 메서드와 만료 흐름 검사 | test_heap_pop_and_expiry_lru_invariants; test_heap_reordering_and_ttl_update | 통과 |
| 76 | 힙 상향·하향 정리 구현 | 소스 및 재정렬 시험 | min_heap.py; test_heap_reordering_and_ttl_update | 통과 |
| 77 | 만료 시간·키 기준 힙 요소 | 엔트리 필드 사용과 TTL 실행 확인 | min_heap.py:_key; test_heap_reordering_and_ttl_update (튜플 자체 입력 호환성은 미검증) | 미확인 |
| 82 | 키 명령 실행 전 만료 정리 | 만료 후 조회·존재·삭제 확인 | test_ttl_reset_and_delete_heap; test_expiration_pruned_before_non_get_commands | 통과 |
| 83 | Redis 스타일 응답 | 성공·정수·nil·오류 확인 | test_basic_and_memory; test_errors; test_eviction_and_oom | 통과 |
| 86 | SET 성공 OK | SET 결과 확인 | test_basic_and_memory | 통과 |
| 87 | SET 후 메모리 초과 시 LRU 제거 | 초과 시 오래된 키 확인 | test_eviction_and_oom | 통과 |
| 88 | SET 덮어쓰기 TTL 초기화 | 덮어쓰기 후 TTL 및 힙 확인 | test_ttl_reset_and_delete_heap | 통과 |
| 91 | 없는/만료 GET은 nil | 만료·제거 후 조회 | test_ttl_reset_and_delete_heap; test_eviction_and_oom | 통과 |
| 92 | 있는 GET은 따옴표 값 반환 | 조회 결과 비교 | test_basic_and_memory; test_quoted_value | 통과 |
| 93 | 성공한 GET만 LRU 갱신 | 조회 후 제거 순서와 만료 정리 검사 | test_eviction_and_oom; test_heap_pop_and_expiry_lru_invariants | 통과 |
| 96 | DEL 존재/부재에 1/0 | 두 경우 확인 | test_basic_and_memory | 통과 |
| 97 | DEL 데이터·TTL·LRU 정리 | 삭제 후 힙 및 데이터 상태 확인 | test_ttl_reset_and_delete_heap; test_heap_pop_and_expiry_lru_invariants | 통과 |
| 100 | EXISTS 존재/부재에 1/0 | 존재·만료 후 확인 | test_basic_and_memory; test_expiration_pruned_before_non_get_commands | 통과 |
| 103 | DBSIZE 키 개수 반환 | 저장 전후 개수 비교 | test_basic_and_memory | 통과 |
| 106 | KEYS 전체 목록 배열 출력 | 저장 키 확인 | test_basic_and_memory; test_expiration_pruned_before_non_get_commands | 통과 |
| 116 | CONFIG SET 음수·비정수 거부 | 음수 및 정수 파싱 오류 확인 | test_errors; main.py:execute | 통과 |
| 117 | maxmemory 0은 무제한 | 0 설정 후 큰 값 저장 | test_overwrite_oom_keeps_existing_state | 통과 |
| 118 | CONFIG 성공 OK 및 오류 표준 | 성공·음수 오류 검사 | test_overwrite_oom_keeps_existing_state; test_errors | 통과 |
| 121 | INFO 세 항목 출력 | 각 필드 확인 | test_basic_and_memory; test_eviction_and_oom; logs/evaluation-demo.log | 통과 |
| 124 | UTF-8 키와 값 바이트 합산 | 한글 입출력·메모리 값 비교 | test_basic_and_memory | 통과 |
| 125 | 자료구조 오버헤드 제외 | 계산식 소스 검토 | main.py:_bytes | 통과 |
| 128 | 제한 이하까지 LRU 제거 | 상태·제거 순서 시험 | test_eviction_and_oom; main.py:_evict | 통과 |
| 129 | 제거 횟수 누적 | 제거 후 카운터 확인 | test_eviction_and_oom | 통과 |
| 132 | 단일 엔트리 초과 시 OOM·저장 금지 | 기존 값 보존 및 OOM 확인 | test_overwrite_oom_keeps_existing_state | 통과 |
| 137 | 없는 키 EXPIRE는 0 | 부재 시 검사 | test_ttl_reset_and_delete_heap | 통과 |
| 138 | 0 이하 EXPIRE 즉시 만료 선택 | 0초 삭제 결과 검사 | test_heap_reordering_and_ttl_update | 통과 |
| 139 | 정상 EXPIRE는 1 | 기한 설정 직후 조회 및 구현 검토 | test_ttl_reset_and_delete_heap; main.py:execute | 통과 |
| 142 | 없는 키 TTL은 -2 | 만료 후 TTL 확인 | test_ttl_reset_and_delete_heap | 통과 |
| 143 | 기한 없는 키 TTL은 -1 | 덮어쓰기 후 TTL 확인 | test_ttl_reset_and_delete_heap | 통과 |
| 144 | 기한 있는 TTL 남은 초 반환 | 가상 시계로 비교 | test_ttl_reset_and_delete_heap | 통과 |
| 147 | 만료 GET 삭제/nil/LRU 미갱신 | 만료 후 리스트 확인 | test_heap_pop_and_expiry_lru_invariants | 통과 |
| 148 | SET 기존 TTL 삭제 | 덮어쓰기 후 기한·힙 확인 | test_ttl_reset_and_delete_heap | 통과 |
| 149 | 없는 키 EXPIRE 0 | 부재 호출 | test_ttl_reset_and_delete_heap | 통과 |
| 150 | DEL 데이터·TTL·LRU 모두 제거 | 삭제 후 세 구조 비교 | test_ttl_reset_and_delete_heap; test_heap_pop_and_expiry_lru_invariants | 통과 |
| 151 | 힙에서 가장 빠른 만료 확인 | 시간 변경과 peek 검증 | test_heap_reordering_and_ttl_update | 통과 |
| 156 | mini-redis 프롬프트 | REPL 별도 프로세스 | test_repl_process; logs/evaluation-demo.log | 통과 |
| 157 | 입력 파싱·반복 실행 | REPL 별도 프로세스 | test_repl_process; logs/evaluation-demo.log | 통과 |
| 158 | exit 또는 quit 종료 | quit 입력 후 종료 | test_repl_process; logs/evaluation-demo.log | 통과 |
| 161 | 알 수 없는 명령 오류 | 명령 오류 확인 | test_errors | 통과 |
| 162 | 인자 수 오류 | 모든 명령 인자 오류 확인 | test_all_argument_counts | 통과 |
| 163 | 정수 파싱 오류 | 잘못된 정수 입력 | test_errors | 통과 |
| 164 | OOM 오류 형식 | OOM 접두어 및 소스 비교 | test_eviction_and_oom; main.py:execute | 통과 |
| 168 | 공백 없는 값 또는 따옴표 값 입력 | 따옴표 값 테스트 | test_quoted_value | 통과 |
| 197 | Python 3.8 이상 | 현재 Python 3.13.5 실제 실행 | logs/evaluation-demo.log; logs/test-results.log (다른 버전 미검증) | 통과 |
| 205 | dict/set/collections 사용 금지 | 구현 AST와 소스 확인 | test_structure_forbidden_apis | 통과 |
| 206 | 내장 컬렉션으로 해시맵/캐시 대체 금지 | 구현 소스 확인 | hash_map.py; main.py | 통과 |
| 209 | 자료구조별 독립 파일 | 파일 존재 확인 | hash_map.py; linked_list.py; min_heap.py | 통과 |
| 210 | 핵심 클래스/함수 주석 또는 docstring | 소스 확인 | main.py; hash_map.py; linked_list.py; min_heap.py | 통과 |
| 213 | 네트워크 미구현 | 소스 확인 | main.py 및 자료구조 모듈 | 통과 |
| 214 | 데이터 영속 저장 미구현 | 소스 확인 | main.py 및 자료구조 모듈 | 통과 |
| 215 | Redis 복잡 자료형 미구현 | 명령 목록·소스 확인 | main.py:execute | 통과 |

## 학습 목표와 선택 사항

명세 49–54행의 네 가지 학습자 설명 목표는 [study-guide.md](study-guide.md)의 원본 항목 2–4와 [lecture.md](lecture.md)에 답변 요점을 준비했으나 **미확인**이다. 명세 71행의 이중 연결 리스트 재사용은 권장 사항이며 별도의 단일 연결 체인으로 구현했다. 명세 170–191행의 보너스는 수행하지 않는다. 명세 216행의 동시성은 요구하지 않는다.
