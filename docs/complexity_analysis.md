# ⏱️ Complexity Analysis

A reference table for every algorithm & data structure in this repository.

## Sorting Algorithms

| Algorithm | Best | Average | Worst | Space | Stable |
|-----------|------|---------|-------|-------|--------|
| Bubble sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Insertion sort | O(n) | O(n²) | O(n²) | O(1) | ✅ |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) | ✅ |
| Quick sort | O(n log n) | O(n log n) | O(n²) | O(log n) | ❌ |
| Heap sort | O(n log n) | O(n log n) | O(n log n) | O(1) | ❌ |

## Graph Algorithms

| Algorithm | Time | Space | Notes |
|-----------|------|-------|-------|
| BFS | O(V + E) | O(V) | shortest path in unweighted graphs |
| DFS | O(V + E) | O(V) | topological sort, cycle detection |
| Dijkstra | O((V + E) log V) | O(V) | non-negative weights only |
| A* | O(E) | O(V) | optimal with an admissible heuristic |

## Dynamic Programming

| Problem | Time | Space |
|---------|------|-------|
| Fibonacci | O(n) | O(1) |
| Longest Common Subsequence | O(m·n) | O(m·n) |
| 0/1 Knapsack | O(n·W) | O(W) |
| Coin Change | O(amount·coins) | O(amount) |
| Edit Distance | O(m·n) | O(m·n) |

## Data Structures

| Structure | Access | Search | Insert | Delete | Space |
|-----------|--------|--------|--------|--------|-------|
| Stack | O(1)* | O(n) | O(1) | O(1) | O(n) |
| Queue | O(1)* | O(n) | O(1) | O(1) | O(n) |
| Binary Search Tree (avg) | O(log n) | O(log n) | O(log n) | O(log n) | O(n) |
| Binary Search Tree (worst) | O(n) | O(n) | O(n) | O(n) | O(n) |
| Union-Find | — | ~O(α(n)) | ~O(α(n)) | — | O(n) |

\* top/front element only.

> α(n) is the inverse Ackermann function — effectively constant for any practical input.
