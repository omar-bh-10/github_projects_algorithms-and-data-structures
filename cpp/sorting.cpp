// Sorting algorithms in C++17 with a small self-test in main().
// Build: g++ -std=c++17 -O2 sorting.cpp -o sorting && ./sorting
#include <bits/stdc++.h>
using namespace std;

// Merge sort - O(n log n) time, O(n) space, stable.
void merge_sort(vector<int>& a, int l, int r) {
    if (l >= r) return;
    int m = l + (r - l) / 2;
    merge_sort(a, l, m);
    merge_sort(a, m + 1, r);
    vector<int> tmp;
    tmp.reserve(r - l + 1);
    int i = l, j = m + 1;
    while (i <= m && j <= r) tmp.push_back(a[i] <= a[j] ? a[i++] : a[j++]);
    while (i <= m) tmp.push_back(a[i++]);
    while (j <= r) tmp.push_back(a[j++]);
    for (int k = 0; k < (int)tmp.size(); ++k) a[l + k] = tmp[k];
}

// Quick sort - O(n log n) average, O(n^2) worst, in-place.
void quick_sort(vector<int>& a, int lo, int hi) {
    if (lo >= hi) return;
    int pivot = a[(lo + hi) / 2], i = lo, j = hi;
    while (i <= j) {
        while (a[i] < pivot) ++i;
        while (a[j] > pivot) --j;
        if (i <= j) swap(a[i++], a[j--]);
    }
    quick_sort(a, lo, j);
    quick_sort(a, i, hi);
}

int main() {
    vector<int> a = {5, 2, 9, 1, 5, 6, 3, 8, 7, 0};
    vector<int> b = a;
    merge_sort(a, 0, (int)a.size() - 1);
    quick_sort(b, 0, (int)b.size() - 1);
    assert(is_sorted(a.begin(), a.end()));
    assert(is_sorted(b.begin(), b.end()));
    cout << "All C++ sorting self-tests passed.\n";
    for (int x : a) cout << x << ' ';
    cout << '\n';
    return 0;
}
