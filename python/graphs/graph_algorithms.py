"""Graph algorithms: BFS, DFS, Dijkstra, and A* search.

Graphs are represented as adjacency dicts:
    unweighted: {node: [neighbor, ...]}
    weighted:   {node: [(neighbor, weight), ...]}
"""
from __future__ import annotations

import heapq
from collections import deque
from typing import Callable, Hashable


def bfs(graph: dict, start: Hashable) -> list:
    """Breadth-first traversal order. Time O(V+E), space O(V)."""
    visited, order, queue = {start}, [], deque([start])
    while queue:
        node = queue.popleft()
        order.append(node)
        for nbr in graph.get(node, []):
            if nbr not in visited:
                visited.add(nbr)
                queue.append(nbr)
    return order


def dfs(graph: dict, start: Hashable) -> list:
    """Depth-first traversal order (iterative). Time O(V+E)."""
    visited, order, stack = set(), [], [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # reversed -> visit neighbors in their natural order
        for nbr in reversed(graph.get(node, [])):
            if nbr not in visited:
                stack.append(nbr)
    return order


def dijkstra(graph: dict, start: Hashable) -> dict:
    """Shortest distances from ``start`` on a non-negative weighted graph.

    Time O((V+E) log V) with a binary heap.
    """
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, node = heapq.heappop(pq)
        if d > dist.get(node, float("inf")):
            continue
        for nbr, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(nbr, float("inf")):
                dist[nbr] = nd
                heapq.heappush(pq, (nd, nbr))
    return dist


def a_star(graph: dict, start: Hashable, goal: Hashable,
           heuristic: Callable[[Hashable, Hashable], float]) -> list | None:
    """A* shortest path. Returns the node path, or None if unreachable.

    ``heuristic(n, goal)`` must be admissible (never overestimate).
    """
    open_set = [(heuristic(start, goal), 0, start)]
    came_from: dict = {}
    g_score = {start: 0}
    while open_set:
        _, g, current = heapq.heappop(open_set)
        if current == goal:
            return _reconstruct(came_from, current)
        for nbr, weight in graph.get(current, []):
            tentative = g + weight
            if tentative < g_score.get(nbr, float("inf")):
                came_from[nbr] = current
                g_score[nbr] = tentative
                f = tentative + heuristic(nbr, goal)
                heapq.heappush(open_set, (f, tentative, nbr))
    return None


def _reconstruct(came_from: dict, current: Hashable) -> list:
    path = [current]
    while current in came_from:
        current = came_from[current]
        path.append(current)
    return path[::-1]
