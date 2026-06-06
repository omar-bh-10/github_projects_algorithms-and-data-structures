import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from python.sorting.sorts import (bubble_sort, insertion_sort, merge_sort,
                                   quick_sort, heap_sort)
from python.graphs.graph_algorithms import bfs, dfs, dijkstra, a_star
from python.dynamic_programming.dp import (fibonacci, longest_common_subsequence,
                                           knapsack_01, coin_change, edit_distance)
from python.data_structures.structures import (Stack, Queue, BinarySearchTree, UnionFind)

SORTS = [bubble_sort, insertion_sort, merge_sort, quick_sort, heap_sort]


def test_sorts_match_builtin():
    for _ in range(20):
        arr = [random.randint(-50, 50) for _ in range(random.randint(0, 30))]
        expected = sorted(arr)
        for fn in SORTS:
            assert fn(arr) == expected, fn.__name__


def test_bfs_dfs():
    g = {1: [2, 3], 2: [4], 3: [4], 4: []}
    assert bfs(g, 1) == [1, 2, 3, 4]
    assert dfs(g, 1)[0] == 1
    assert set(dfs(g, 1)) == {1, 2, 3, 4}


def test_dijkstra():
    g = {"a": [("b", 1), ("c", 4)], "b": [("c", 2)], "c": []}
    assert dijkstra(g, "a") == {"a": 0, "b": 1, "c": 3}


def test_a_star_grid():
    g = {(0, 0): [((0, 1), 1), ((1, 0), 1)],
         (0, 1): [((1, 1), 1)], (1, 0): [((1, 1), 1)], (1, 1): []}
    manhattan = lambda n, goal: abs(n[0] - goal[0]) + abs(n[1] - goal[1])
    path = a_star(g, (0, 0), (1, 1), manhattan)
    assert path[0] == (0, 0) and path[-1] == (1, 1)


def test_dp():
    assert fibonacci(10) == 55
    assert longest_common_subsequence("ABCBDAB", "BDCAB") == 4
    assert knapsack_01([1, 3, 4, 5], [1, 4, 5, 7], 7) == 9
    assert coin_change([1, 2, 5], 11) == 3
    assert coin_change([2], 3) == -1
    assert edit_distance("kitten", "sitting") == 3


def test_data_structures():
    s = Stack(); s.push(1); s.push(2)
    assert s.pop() == 2 and len(s) == 1
    q = Queue(); q.enqueue("a"); q.enqueue("b")
    assert q.dequeue() == "a"
    bst = BinarySearchTree()
    for x in [5, 3, 8, 1, 4]:
        bst.insert(x)
    assert bst.inorder() == [1, 3, 4, 5, 8]
    assert bst.contains(4) and not bst.contains(99)
    uf = UnionFind(5)
    assert uf.union(0, 1) and uf.union(1, 2)
    assert uf.find(0) == uf.find(2)
    assert uf.find(0) != uf.find(3)
