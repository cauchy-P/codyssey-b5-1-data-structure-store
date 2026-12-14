# Mini Redis

Python 3.8 이상에서 `python3 main.py`로 실행한다. 명령은 SET, GET, DEL, EXISTS, DBSIZE, KEYS, CONFIG SET maxmemory, INFO memory, EXPIRE, TTL이며 `exit` 또는 `quit`으로 종료한다. 따옴표로 값을 묶을 수 있다. 제한 메모리는 UTF-8 키와 값의 바이트 수만 합산한다. 0은 무제한이다.

`python3 -m unittest discover -s tests -v`로 자동 검증한다. `./tests/check-completion.sh`는 자동 테스트와 미완료된 수동 동료 평가를 확인한다. 종료 코드 1은 전체 평가 완료가 아님을 나타낸다. 네트워크와 영속 저장은 제공하지 않는다.

## 학습 자료

- [짧은 강의](lecture.md): 핵심 개념, 구현 선택과 응용 연습.
- [동료 평가 체크리스트](study-guide.md): 평가 항목별 설명 요점과 상태.

## 실행 증거

- `logs/evaluation-demo.log`: 실제 REPL 프로세스에 전달한 입력과 수집한 표준 출력·오류, 종료 코드.
- `logs/test-results.log`: 실제 자동 테스트 실행 결과.
- `requirements-checklist.md`: 명세의 개별 필수 요구, 증거와 상태.
- `verification-checklist.md`: 평가 항목과 확인 방법의 연결.
- `logs/completion-results.log`: 동료 평가가 미확인인 현재 완료 점검 결과.

### Git 완료 점검 훅

이 저장소는 `core.hooksPath`를 `.githooks`로 설정해 `git push` 전에 `tests/check-completion.sh`를 실행한다. 동료 평가 미확인 또는 테스트 실패 시 push가 차단된다. 로컬 설정은 복제본에 전파되지 않으므로 새 복제본에서는 `git config core.hooksPath .githooks`를 실행해야 한다. 이 훅은 에이전트 종료를 직접 가로채지 않으며, 완료 판정 전 `./tests/check-completion.sh`를 별도로 실행해야 한다. `logs/git-hook-evidence.log`는 임시 로컬 저장소를 대상으로 한 실제 dry-run에서 미확인 상태가 push를 차단한 결과다.

로컬 단위 테스트 파일 `tests/test_main.py`는 로컬 작업 공간에서 관리합니다. 공개 저장소에는 실행 기록과 완료 점검 스크립트가 포함됩니다.
