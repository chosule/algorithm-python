"""
문제: Climbing Stairs
난이도: 쉬움
출처: LeetCode 70
링크: https://leetcode.com/problems/climbing-stairs/

문제 설명:
계단이 n개 있다. 한 번에 1칸 또는 2칸을 오를 수 있을 때,
꼭대기(n번째 계단)에 오르는 서로 다른 방법의 수를 리턴한다.

제약 조건:
- 1 <= n <= 45

예제:
입력: n = 2
출력: 2   (1+1, 2)

입력: n = 3
출력: 3   (1+1+1, 1+2, 2+1)
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402


def solution(n):
    """
    시간복잡도: O(n)
    공간복잡도: O(1)

    접근 방법:
    1. n번째 계단에 도착하기 직전 위치는 (n-1)번째(1칸 오름) 또는 (n-2)번째(2칸 오름)뿐이다.
    2. 그래서 ways(n) = ways(n-1) + ways(n-2). 피보나치 수열과 같은 점화식이다.
    3. 바로 앞 두 값만 필요하므로 배열 없이 변수 두 개로 갱신한다.
    """
    prev, curr = 1, 1  # ways(0), ways(1)

    for _ in range(n - 1):
        prev, curr = curr, prev + curr

    return curr


test_cases = [
    TestCase(name="LeetCode 예제 1", input=(2,), expected=2),
    TestCase(name="LeetCode 예제 2", input=(3,), expected=3),
    TestCase(name="계단 1개", input=(1,), expected=1),
    TestCase(name="n = 5", input=(5,), expected=8),
    TestCase(name="최댓값", input=(45,), expected=1836311903),
]

if __name__ == "__main__":
    run_tests(solution, test_cases)
