"""
문제: Rotate Image
난이도: 보통
출처: LeetCode 48
링크: https://leetcode.com/problems/rotate-image/

문제 설명:
n x n 2차원 행렬 matrix가 주어진다. 이 행렬을 시계 방향으로 90도 회전시킨다.
새 행렬을 만들지 않고 입력 행렬을 직접(in-place) 수정해야 한다.
(LeetCode에서는 리턴값이 없지만, 여기서는 테스트를 위해 수정한 matrix를 리턴한다.)

제약 조건:
- n == matrix.length == matrix[i].length
- 1 <= n <= 20
- -1000 <= matrix[i][j] <= 1000

예제:
입력: matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
출력: [[7, 4, 1], [8, 5, 2], [9, 6, 3]]

입력: matrix = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
출력: [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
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
    for i in range(len(matrix)):
        for j in range(len(matrix)):
            # print(f"--> {matrix[i][j]}")
            if j < i:
                tem = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = tem

        # print(f"{matrix[i]}")  


    for v in matrix:
        v.reverse()

    
    return matrix
    print("?",matrix)


test_cases = [
    TestCase(
        name="LeetCode 예제 1",
        input=([[1, 2, 3], [4, 5, 6], [7, 8, 9]],),
        expected=[[7, 4, 1], [8, 5, 2], [9, 6, 3]],
    ),
    TestCase(
        name="LeetCode 예제 2",
        input=([[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]],),
        expected=[[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]],
    ),
    TestCase(name="1x1", input=([[1]],), expected=[[1]]),
    TestCase(name="2x2", input=([[1, 2], [3, 4]],), expected=[[3, 1], [4, 2]]),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
