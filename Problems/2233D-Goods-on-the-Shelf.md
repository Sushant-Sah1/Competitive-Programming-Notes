# Goods on the Shelf
[2233D](https://codeforces.com/problemset/problem/2233/D) | Rating: 1900 | Status: solved after contest | `#start-from-the-end` `#pruning`

**Topics**
- [Start From The End](../Topics/Start-From-The-End.md): ask what one swap does to a finished shelf, not which shelves can be fixed
- [Pruning](../Topics/Pruning.md): only a few swaps can help, so try them all

## Problem
You may swap two elements at most once. Can every value end up in one continuous block? n <= 2e5.

## Logic flow
1. Start from a finished shelf (each value is one block) and do one swap. A value can break into at most 3 blocks.
2. A swap can be undone, so in the given array: any value with more than 3 blocks means NO.
3. No value with 2 or 3 blocks: already YES.
4. Otherwise take one broken value `e`. A good swap must move an `e`.
5. The `e` that moves is the outermost one, first or last. It goes right next to some block of `e`.
6. Try both movers with every place next to a block of `e`, and check the array in O(n log n). That is at most 12 tries.

```
. . e e . e . . e e e . .
  ^     ^   ^ ^       ^      places next to a block of e
    M               M        the two movers: first e and last e
```

## What went wrong
- **In contest, 3 WAs on test 2:** listed every pattern by hand (`bcbc`, `bcbcb`, `bcbcbc`, `a x a`...). Too many cases to get right.
- **After contest, WA on test 3:** the place just left of a block was saved only for the first block. Saving it for every block gave AC.

## Keep in mind
Too many cases from one side? Look from the other side: take the finished state and apply the operation to it.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/154371): same idea. For each block [l, r] of the broken value it collects `l-1, l, r, r+1` and tries every pair, so you don't need to prove which `e` moves.

<details><summary><b>Code</b> (your accepted solution, shortened)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

// is every value one block?
bool good(const vector<ll>& a) {
    set<ll> seen;
    for (size_t i = 0; i < a.size(); i++)
        if (i == 0 || a[i] != a[i - 1])
            if (!seen.insert(a[i]).second) return false;
    return true;
}

void f() {
    int n; cin >> n;
    vector<ll> a(n);
    for (auto &x : a) cin >> x;

    map<ll, vector<pair<int,int>>> blocks;     // value -> its blocks [l, r]
    for (int i = 0; i < n; ) {
        int j = i;
        while (j + 1 < n && a[j + 1] == a[i]) j++;
        blocks[a[i]].push_back({i, j});
        i = j + 1;
    }
    ll e = -1;
    for (auto &[val, b] : blocks) {
        if (b.size() > 3) { cout << "NO\n"; return; }
        if (b.size() > 1) e = val;
    }
    if (e == -1) { cout << "YES\n"; return; }

    auto &b = blocks[e];
    for (int from : {b.front().first, b.back().second})
        for (auto &[l, r] : b)
            for (int to : {l - 1, r + 1}) {
                if (to < 0 || to >= n) continue;
                swap(a[from], a[to]);
                bool ok = good(a);
                swap(a[from], a[to]);
                if (ok) { cout << "YES\n"; return; }
            }
    cout << "NO\n";
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t; cin >> t;
    while (t--) f();
}
```
</details>
