"""
문제: 로봇이 원점으로 돌아오나 (Robot Return to Origin)
난이도: 쉬움
출처: LeetCode 657
링크: https://leetcode.com/problems/robot-return-to-origin/

문제 설명:
로봇이 2차원 평면의 원점 (0, 0)에서 출발한다.
이동 순서를 담은 문자열 moves가 주어지고, 각 글자는 한 칸 이동을 뜻한다.
- 'U': 위, 'D': 아래, 'L': 왼쪽, 'R': 오른쪽
모든 이동을 마친 뒤 로봇이 원점으로 돌아왔으면 True, 아니면 False를 리턴하라.
(로봇이 바라보는 방향은 상관없고, 한 번에 움직이는 거리는 항상 같다.)

제약 조건:
- 1 <= moves의 길이 <= 2 * 10^4
- moves는 'U', 'D', 'L', 'R'로만 이루어져 있다

예제:
입력: moves = "UD"   출력: True   (위로 한 칸, 아래로 한 칸)
입력: moves = "LL"   출력: False  (왼쪽으로 두 칸 이동한 상태)
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402


def solution(moves):
    x = 0
    y = 0

    for m in range(len(moves)):
        if moves[m] == "U":
            y += 1
        elif moves[m] == "D":
            y -= 1
        elif moves[m] == "L":
            x -= 1
        else:
            x += 1

    if x == 0 and y == 0:
        return True
    else:
        return False

test_cases = [
    TestCase(name="LeetCode 예제 1", input=("UD",), expected=True),
    TestCase(name="LeetCode 예제 2", input=("LL",), expected=False),
    TestCase(name="네 방향 한 바퀴", input=("URDL",), expected=True),
    TestCase(name="한 번만 이동", input=("R",), expected=False),
    TestCase(name="세로는 맞고 가로는 다름", input=("UDLRR",), expected=False),
    TestCase(name="순서가 섞여도 개수만 같으면", input=("RRUULDLD",), expected=True),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
