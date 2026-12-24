"""
문제: Container With Most Water
난이도: 보통
출처: LeetCode 11
링크: https://leetcode.com/problems/container-with-most-water/

문제 설명:
길이 n인 정수 배열 height가 주어진다. i번째 세로선은 (i, 0)에서 (i, height[i])까지 그어져 있다.
세로선 두 개를 골라 x축과 함께 컨테이너를 만들 때, 담을 수 있는 물의 최대 양을 리턴한다.
컨테이너를 기울일 수는 없다.

제약 조건:
- n == height.length
- 2 <= n <= 10^5
- 0 <= height[i] <= 10^4

예제:
입력: height = [1, 8, 6, 2, 5, 4, 8, 3, 7]
출력: 49   (인덱스 1과 8: 너비 7 x 높이 min(8, 7) = 49)

입력: height = [1, 1]
출력: 1
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402


def solution(height):
    """
    시간복잡도: O(n)
    공간복잡도: O(1)

    접근 방법:
    1. 포인터를 양 끝(left, right)에 두고 시작한다. 너비가 가장 넓은 후보다.
    2. 물의 양은 (right - left) * min(height[left], height[right]).
    3. 포인터를 안쪽으로 옮기면 너비는 반드시 줄어든다.
       그러므로 높이를 키울 가능성이 있는 쪽, 즉 더 낮은 선 쪽 포인터를 옮긴다.
       (높은 쪽을 옮기면 높이는 낮은 선에 막혀 늘지 않고 너비만 줄어서 손해다.)
    4. 두 포인터가 만날 때까지 최댓값을 갱신한다.
    """
    left, right = 0, len(height) - 1
    best = 0

    while left < right:
        area = (right - left) * min(height[left], height[right])
        best = max(best, area)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return best


test_cases = [
    TestCase(name="LeetCode 예제 1", input=([1, 8, 6, 2, 5, 4, 8, 3, 7],), expected=49),
    TestCase(name="LeetCode 예제 2", input=([1, 1],), expected=1),
    TestCase(name="높이가 모두 0", input=([0, 0, 0],), expected=0),
    TestCase(name="양 끝이 가장 높음", input=([9, 1, 1, 1, 9],), expected=36),
    TestCase(name="점점 높아짐", input=([1, 2, 3, 4, 5],), expected=6),
    TestCase(name="가운데 두 선이 가장 높음", input=([1, 2, 10, 10, 2, 1],), expected=10),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
