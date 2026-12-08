"""
문제: Game of Life
난이도: 보통
출처: LeetCode 289
링크: https://leetcode.com/problems/game-of-life/

문제 설명:
m x n 격자 board의 각 칸은 살아 있는 세포(1) 또는 죽은 세포(0)다.
각 세포는 주변 8칸(가로, 세로, 대각선)의 이웃을 보고 다음 규칙에 따라 다음 상태가 된다.
1. 살아 있는 세포의 살아 있는 이웃이 2개 미만이면 죽는다. (인구 부족)
2. 살아 있는 세포의 살아 있는 이웃이 2개 또는 3개면 다음 세대에도 산다.
3. 살아 있는 세포의 살아 있는 이웃이 3개 초과면 죽는다. (인구 과잉)
4. 죽은 세포의 살아 있는 이웃이 정확히 3개면 살아난다. (번식)
모든 칸은 현재 상태를 기준으로 동시에 바뀐다. board를 다음 세대 상태로 바꿔라.
새 격자를 만들지 않고 입력 board를 직접(in-place) 수정하는 것이 추가 과제다.
(LeetCode에서는 리턴값이 없지만, 여기서는 테스트를 위해 수정한 board를 리턴한다.)

제약 조건:
- m == board.length, n == board[i].length
- 1 <= m, n <= 25
- board[i][j]는 0 또는 1

예제:
입력: board = [[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]]
출력: [[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]]

입력: board = [[1, 1], [1, 0]]
출력: [[1, 1], [1, 1]]
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402


def solution(board):
    """
    시간복잡도: O(m * n)
    공간복잡도: O(1)

    접근 방법:
    1. 모든 칸이 "현재 상태" 기준으로 동시에 바뀌어야 하므로, 바로 덮어쓰면 이웃 계산이 틀어진다.
    2. 각 칸의 두 번째 비트에 다음 상태를 기록한다. 첫 번째 비트(현재 상태)는 그대로 둔다.
       - 이웃을 셀 때는 board[r][c] & 1 로 현재 상태만 읽는다.
    3. 전부 기록한 뒤 각 칸을 오른쪽으로 한 비트 밀어(>> 1) 다음 상태로 바꾼다.
    """
    m, n = len(board), len(board[0])
    for r in range(m):
        for c in range(n):
            live = 0
            for dr in (-1, 0, 1):
                for dc in (-1, 0, 1):
                    if (dr or dc) and 0 <= r + dr < m and 0 <= c + dc < n:
                        live += board[r + dr][c + dc] & 1
            if live == 3 or (live == 2 and board[r][c] & 1):
                board[r][c] |= 2
    for r in range(m):
        for c in range(n):
            board[r][c] >>= 1
    return board


test_cases = [
    TestCase(
        name="LeetCode 예제 1",
        input=([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]],),
        expected=[[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]],
    ),
    TestCase(name="LeetCode 예제 2", input=([[1, 1], [1, 0]],), expected=[[1, 1], [1, 1]]),
    TestCase(name="혼자 사는 세포는 죽음", input=([[1]],), expected=[[0]]),
    TestCase(name="죽은 칸 하나", input=([[0]],), expected=[[0]]),
    TestCase(
        name="세로 막대가 가로 막대로",
        input=([[0, 1, 0], [0, 1, 0], [0, 1, 0]],),
        expected=[[0, 0, 0], [1, 1, 1], [0, 0, 0]],
    ),
    TestCase(name="2x2 블록은 그대로", input=([[1, 1], [1, 1]],), expected=[[1, 1], [1, 1]]),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
