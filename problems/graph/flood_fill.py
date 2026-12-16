"""
문제: Flood Fill
난이도: 쉬움
출처: LeetCode 733
링크: https://leetcode.com/problems/flood-fill/

문제 설명:
m x n 크기의 image가 주어지고, 각 칸의 값은 픽셀 색이다.
시작 칸 (sr, sc)와 새 색 color가 주어진다. 시작 칸과 상하좌우로 이어져 있으면서
시작 칸의 원래 색과 같은 칸들을 모두 color로 칠한 image를 리턴한다.

제약 조건:
- 1 <= m, n <= 50
- 0 <= image[i][j], color < 2^16
- 0 <= sr < m, 0 <= sc < n

예제:
입력: image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]], sr = 1, sc = 1, color = 2
출력: [[2, 2, 2], [2, 2, 0], [2, 0, 1]]

입력: image = [[0, 0, 0], [0, 0, 0]], sr = 0, sc = 0, color = 0
출력: [[0, 0, 0], [0, 0, 0]]
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402


def solution(image, sr, sc, color):
    """
    시간복잡도: O(m * n)
    공간복잡도: O(m * n)  (스택)

    접근 방법:
    1. 시작 칸의 원래 색을 기억한다. 새 색과 같으면 바꿀 것이 없으므로 바로 리턴한다.
       (이 확인이 없으면 칠한 칸을 계속 다시 방문한다.)
    2. 스택을 이용한 DFS로 상하좌우를 살피며, 원래 색인 칸만 칠하고 스택에 넣는다.
    3. 칠하는 것이 곧 방문 표시라서 별도의 visited가 필요 없다.
    """
    original = image[sr][sc]
    if original == color:
        return image

    rows, cols = len(image), len(image[0])
    image[sr][sc] = color
    stack = [(sr, sc)]

    while stack:
        r, c = stack.pop()
        for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if 0 <= nr < rows and 0 <= nc < cols and image[nr][nc] == original:
                image[nr][nc] = color
                stack.append((nr, nc))

    return image


test_cases = [
    TestCase(
        name="LeetCode 예제 1",
        input=([[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2),
        expected=[[2, 2, 2], [2, 2, 0], [2, 0, 1]],
    ),
    TestCase(
        name="LeetCode 예제 2 (새 색 = 원래 색)",
        input=([[0, 0, 0], [0, 0, 0]], 0, 0, 0),
        expected=[[0, 0, 0], [0, 0, 0]],
    ),
    TestCase(name="1x1", input=([[1]], 0, 0, 5), expected=[[5]]),
    TestCase(
        name="대각선은 이어지지 않음",
        input=([[1, 0], [0, 1]], 0, 0, 3),
        expected=[[3, 0], [0, 1]],
    ),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
