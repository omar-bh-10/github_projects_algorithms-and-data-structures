"""Classic sorting algorithms with complexity annotations.

All functions return a new sorted list and do not mutate the input.

| Algorithm      | Best       | Average    | Worst      | Space   | Stable |
|----------------|------------|------------|------------|---------|--------|
| Bubble sort    | O(n)       | O(n^2)     | O(n^2)     | O(1)    | Yes    |
| Insertion sort | O(n)       | O(n^2)     | O(n^2)     | O(1)    | Yes    |
| Merge sort     | O(n log n) | O(n log n) | O(n log n) | O(n)    | Yes    |
| Quick sort     | O(n log n) | O(n log n) | O(n^2)     | O(log n)| No     |
| Heap sort      | O(n log n) | O(n log n) | O(n log n) | O(1)    | No     |
"""
from __future__ import annotations

import heapq


def bubble_sort(arr: list) -> list:
    a = list(arr)
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:  # already sorted -> early exit (best case O(n))
            break
    return a


def insertion_sort(arr: list) -> list:
    a = list(arr)
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def merge_sort(arr: list) -> list:
    if len(arr) <= 1:
        return list(arr)
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return _merge(left, right)


def _merge(left: list, right: list) -> list:
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i]); i += 1
        else:
            result.append(right[j]); j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr: list) -> list:
    a = list(arr)
    _quick(a, 0, len(a) - 1)
    return a


def _quick(a: list, lo: int, hi: int) -> None:
    if lo >= hi:
        return
    pivot = a[(lo + hi) // 2]
    i, j = lo, hi
    while i <= j:
        while a[i] < pivot:
            i += 1
        while a[j] > pivot:
            j -= 1
        if i <= j:
            a[i], a[j] = a[j], a[i]
            i += 1
            j -= 1
    _quick(a, lo, j)
    _quick(a, i, hi)


def heap_sort(arr: list) -> list:
    h = list(arr)
    heapq.heapify(h)
    return [heapq.heappop(h) for _ in range(len(h))]
