"""
문제: Maximum Depth of Binary Tree
난이도: 쉬움
출처: LeetCode 104
링크: https://leetcode.com/problems/maximum-depth-of-binary-tree/

문제 설명:
이진 트리의 루트 root가 주어진다. 트리의 최대 깊이를 리턴한다.
최대 깊이는 루트에서 가장 먼 리프 노드까지 가는 경로의 노드 개수다.

노드는 val, left, right를 가진다. (utils/tree.py의 TreeNode)

제약 조건:
- 0 <= 노드 개수 <= 10^4
- -100 <= node.val <= 100

예제:
입력: root = [3, 9, 20, None, None, 15, 7]
출력: 3

입력: root = [1, None, 2]
출력: 2
"""

import sys
from pathlib import Path

_here = Path(__file__).resolve().parent
for _parent in (_here, *_here.parents):
    if (_parent / "utils" / "test_helper.py").exists():
        sys.path.insert(0, str(_parent))
        break

from utils.test_helper import TestCase, run_tests  # noqa: E402
from utils.tree import TreeNode, from_list  # noqa: E402,F401


def solution(root):
    """
    시간복잡도: O(n)
    공간복잡도: O(h)  (h = 트리 높이, 재귀 호출 스택)

    접근 방법:
    1. 노드가 없으면 깊이는 0이다. (재귀의 종료 조건)
    2. 왼쪽 서브트리와 오른쪽 서브트리의 깊이를 각각 재귀로 구한다.
    3. 둘 중 큰 값에 자기 자신 1을 더한다.

    주의: 노드가 한쪽으로만 10^4개 이어지면 파이썬 기본 재귀 제한(1000)을 넘는다.
    그런 입력까지 처리하려면 큐를 이용한 BFS로 레벨 수를 세면 된다.
    """
    if root is None:
        return 0
    return 1 + max(solution(root.left), solution(root.right))


def run(values):
    """테스트는 레벨 순서 리스트로 적고, 트리로 바꿔 solution에 넘긴다."""
    return solution(from_list(values))


test_cases = [
    TestCase(name="LeetCode 예제 1", input=([3, 9, 20, None, None, 15, 7],), expected=3),
    TestCase(name="LeetCode 예제 2", input=([1, None, 2],), expected=2),
    TestCase(name="빈 트리", input=([],), expected=0),
    TestCase(name="노드 하나", input=([0],), expected=1),
    TestCase(name="왼쪽으로만 이어짐", input=([1, 2, None, 3, None, 4],), expected=4),
]

if __name__ == "__main__":
    run_tests(run, test_cases)
