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
    # while matrix:
    top = 0
    bottom = len(matrix) - 1
    right = len(matrix[0]) - 1
    left = 0
    result = []


    # 왼쪽에서 오른쪽으로 
    for i in range(left,right+1):
        arr = matrix[left][i]
        result.append(arr)
    
    top += 1
    

    for r in range(top, bottom + 1):
        result.append(matrix[r][right])
    
    right -= 1
    print("right",right)
    for l in range(right,left):
        print("l",l)

    
        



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
