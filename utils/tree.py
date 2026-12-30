"""이진 트리 문제용 노드와 변환 함수

TreeNode를 문제 파일 안에 두면 scripts/practice.py가 클래스 메서드를 지워버리므로
여기에 따로 둔다. 테스트는 LeetCode처럼 레벨 순서 리스트로 적고 from_list로 변환한다.
"""

from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def from_list(values):
    """[3, 9, 20, None, None, 15, 7] 처럼 레벨 순서로 적은 리스트를 트리로 만든다."""
    if not values or values[0] is None:
        return None

    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = TreeNode(values[i])
                setattr(node, side, child)
                queue.append(child)
            i += 1
    return root
