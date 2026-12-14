#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
test -f tests/test_main.py || { printf '%s\n' '테스트 파일이 없습니다: tests/test_main.py' >&2; exit 1; }
python3 -m unittest discover -s tests -v
test -f docs/study-guide.md
if grep -F -- '- [ ]' docs/study-guide.md >/dev/null; then
  printf '%s\n' '미확인: 학습자료의 체크 항목을 실제 동료 평가로 확인해야 합니다.'
  exit 1
fi
printf '%s\n' '자동 테스트와 기록된 동료 평가 확인이 통과했습니다.'
