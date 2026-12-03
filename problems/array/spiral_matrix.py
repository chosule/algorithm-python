"""
문제: Spiral Matrix
난이도: 보통
출처: LeetCode 54
링크: https://leetcode.com/problems/spiral-matrix/

문제 설명:
m x n 크기의 행렬 matrix가 주어진다. 왼쪽 위에서 시작해 시계 방향 나선 순서로
모든 원소를 돌며 그 값을 순서대로 리스트로 리턴한다.

제약 조건:
- 1 <= m, n <= 10
- -100 <= matrix[i][j] <= 100

예제:
입력: matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
출력: [1, 2, 3, 6, 9, 8, 7, 4, 5]

입력: matrix = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
출력: [1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7]
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402


def solution(matrix):
    """
    시간복잡도: O(m * n)
    공간복잡도: O(1)  (결과 리스트 제외)

    접근 방법:
    1. top, bottom, left, right 네 경계를 두고, 바깥 테두리부터 한 겹씩 벗겨 나간다.
    2. 한 겹마다 위 → 오른쪽 → 아래 → 왼쪽 순서로 돌고, 돌 때마다 해당 경계를 안쪽으로 줄인다.
    3. 행이나 열이 하나뿐인 경우 같은 줄을 두 번 돌게 되므로, 아래/왼쪽 방향은
       경계가 아직 유효한지(top <= bottom, left <= right) 확인한 뒤에만 돈다.
    """
    result = []
    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:
        for c in range(left, right + 1):
            result.append(matrix[top][c])
        top += 1

        for r in range(top, bottom + 1):
            result.append(matrix[r][right])
        right -= 1

        if top <= bottom:
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1

        if left <= right:
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1

    return result


test_cases = [
    TestCase(
        name="LeetCode 예제 1",
        input=([[1, 2, 3], [4, 5, 6], [7, 8, 9]],),
        expected=[1, 2, 3, 6, 9, 8, 7, 4, 5],
    ),
    TestCase(
        name="LeetCode 예제 2",
        input=([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],),
        expected=[1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7],
    ),
    TestCase(name="1x1", input=([[1]],), expected=[1]),
    TestCase(name="행 하나", input=([[1, 2, 3]],), expected=[1, 2, 3]),
    TestCase(name="열 하나", input=([[1], [2], [3]],), expected=[1, 2, 3]),
    TestCase(
        name="세로로 긴 행렬",
        input=([[1, 2], [3, 4], [5, 6], [7, 8]],),
        expected=[1, 2, 4, 6, 8, 7, 5, 3],
    ),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
