"""
문제: Game of Life
난이도: 보통
출처: LeetCode 289
링크: https://leetcode.com/problems/game-of-life/

문제 설명:
m x n 크기의 보드 board가 주어진다. 각 칸은 살아 있으면 1, 죽어 있으면 0이다.
각 칸은 주변 8칸(가로, 세로, 대각선)을 이웃으로 하며, 다음 규칙으로 다음 세대가 된다.

1. 살아 있는 칸의 살아 있는 이웃이 2개 미만이면 죽는다.
2. 살아 있는 칸의 살아 있는 이웃이 2개 또는 3개면 계속 산다.
3. 살아 있는 칸의 살아 있는 이웃이 3개보다 많으면 죽는다.
4. 죽은 칸의 살아 있는 이웃이 정확히 3개면 살아난다.

모든 칸은 동시에 바뀐다. board를 직접(in-place) 수정해 다음 세대를 만든다.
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
    공간복잡도: O(1)  (입력 보드를 직접 수정)

    접근 방법:
    1. 칸을 바로 바꾸면 뒤의 칸이 이웃을 셀 때 바뀐 값을 보게 된다.
    2. 그래서 첫 번째 순회에서는 임시 값을 쓴다.
       2 = 원래 살아 있었는데 이번에 죽음, 3 = 원래 죽어 있었는데 이번에 살아남.
    3. 이웃을 셀 때 "원래 살아 있던 칸"은 값이 1 또는 2인 칸이다.
    4. 두 번째 순회에서 2 -> 0, 3 -> 1로 정리한다.
    """
    rows, cols = len(board), len(board[0])

    for r in range(rows):
        for c in range(cols):
            live = 0
            for nr in range(max(r - 1, 0), min(r + 2, rows)):
                for nc in range(max(c - 1, 0), min(c + 2, cols)):
                    if (nr, nc) != (r, c) and board[nr][nc] in (1, 2):
                        live += 1

            if board[r][c] == 1 and (live < 2 or live > 3):
                board[r][c] = 2
            elif board[r][c] == 0 and live == 3:
                board[r][c] = 3

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == 2:
                board[r][c] = 0
            elif board[r][c] == 3:
                board[r][c] = 1

    return board


test_cases = [
    TestCase(
        name="LeetCode 예제 1",
        input=([[0, 1, 0], [0, 0, 1], [1, 1, 1], [0, 0, 0]],),
        expected=[[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 1, 0]],
    ),
    TestCase(
        name="LeetCode 예제 2",
        input=([[1, 1], [1, 0]],),
        expected=[[1, 1], [1, 1]],
    ),
    TestCase(name="혼자인 칸은 죽음", input=([[1]],), expected=[[0]]),
    TestCase(
        name="깜빡이(동시에 바뀌어야 함)",
        input=([[0, 0, 0], [1, 1, 1], [0, 0, 0]],),
        expected=[[0, 1, 0], [0, 1, 0], [0, 1, 0]],
    ),
    TestCase(
        name="이웃이 너무 많으면 죽음",
        input=([[1, 1, 1], [1, 1, 1], [1, 1, 1]],),
        expected=[[1, 0, 1], [0, 0, 0], [1, 0, 1]],
    ),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
