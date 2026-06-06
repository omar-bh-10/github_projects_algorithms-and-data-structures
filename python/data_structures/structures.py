"""Fundamental data structures implemented from scratch."""
from __future__ import annotations

from typing import Any, Optional


class Stack:
    """LIFO stack. All operations O(1)."""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item: Any) -> None:
        self._items.append(item)

    def pop(self) -> Any:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> Any:
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


class Queue:
    """FIFO queue backed by a deque. All operations O(1)."""

    def __init__(self) -> None:
        from collections import deque
        self._items = deque()

    def enqueue(self, item: Any) -> None:
        self._items.append(item)

    def dequeue(self) -> Any:
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


class _BSTNode:
    __slots__ = ("key", "left", "right")

    def __init__(self, key: Any) -> None:
        self.key = key
        self.left: Optional[_BSTNode] = None
        self.right: Optional[_BSTNode] = None


class BinarySearchTree:
    """Unbalanced BST. Average O(log n) ops, worst O(n)."""

    def __init__(self) -> None:
        self.root: Optional[_BSTNode] = None

    def insert(self, key: Any) -> None:
        self.root = self._insert(self.root, key)

    def _insert(self, node: Optional[_BSTNode], key: Any) -> _BSTNode:
        if node is None:
            return _BSTNode(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def contains(self, key: Any) -> bool:
        node = self.root
        while node:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def inorder(self) -> list:
        """Sorted traversal of the tree."""
        result: list = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node: Optional[_BSTNode], out: list) -> None:
        if node:
            self._inorder(node.left, out)
            out.append(node.key)
            self._inorder(node.right, out)


class UnionFind:
    """Disjoint-set with path compression + union by rank. ~O(alpha(n))."""

    def __init__(self, n: int) -> None:
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]  # path compression
            x = self.parent[x]
        return x

    def union(self, a: int, b: int) -> bool:
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        return True
