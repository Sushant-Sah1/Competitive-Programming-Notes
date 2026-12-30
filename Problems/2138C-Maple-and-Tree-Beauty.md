# Maple and Tree Beauty (Easy and Hard)
[2138C1](https://codeforces.com/problemset/problem/2138/C1), [2138C2](https://codeforces.com/problemset/problem/2138/C2) | Rating: 1800, 2000 | Status: solved | `#trees` `#knapsack` `#pruning`

**Topics**
- [Trees](../Topics/Trees.md): group nodes by level, only levels up to the nearest leaf matter
- [Knapsack](../Topics/Knapsack.md): can some level sizes add up to the number of zeros? Bitset for the hard version
- [Pruning](../Topics/Pruning.md): the answer is only `dmin` or `dmin - 1`, so one check is enough

## Problem
Label a rooted tree with exactly `k` zeros and `n-k` ones. Each leaf gives the string of labels from the root to it. Make the longest common subsequence of all these strings as long as possible.

## Logic flow
1. The answer can't be longer than the shortest string: `dmin`, the depth of the nearest leaf (root has depth 1).
2. To reach `dmin`, every level from 1 to `dmin` must have one single label.
3. Nodes below level `dmin` can take any label.
4. So some levels take label 0 and the rest take label 1. Pick levels with total size `z <= k` and make `z` as big as possible (subset sum).
5. The other levels need `total - z` ones. If that is at most `n - k`, the answer is `dmin`. Otherwise it is `dmin - 1`.

```mermaid
graph TD
  A["1"] --> B["2"]
  A --> C["3"]
  B --> D["4"]
  B --> E["5"]
  C --> F["6"]
  C --> G["7"]
```
Level sizes are 1, 2, 4. With k = 3 zeros: 1 + 2 = 3, so levels 1 and 2 are all 0, level 3 is all 1, and the answer is 3.

## Why at most one level is lost
Colour the nodes level by level: all `k` zeros first, then the ones. Only the level where the zeros run out can be mixed. Drop that level and `dmin - 1` levels are still clean.

## Hard version
Same solution, but the subset sum uses a bitset: `dp |= dp << size`.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/146172): same solution. Your proof above is simpler than the one there. Worth knowing: level sizes add up to at most n, so there are only about sqrt(n) different sizes. Group equal sizes and split the counts into 1, 2, 4... to get O(n sqrt n).

<details><summary><b>Code</b> (your accepted hard version, shortened)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;

const int MAXK = 200001;

void f() {
    int n, k; cin >> n >> k;
    vector<int> par(n + 1), depth(n + 1), level(n + 1);
    vector<bool> leaf(n + 1, true);
    depth[1] = 1;
    for (int i = 2; i <= n; i++) {
        cin >> par[i];                       // par[i] < i, so its depth is known
        depth[i] = depth[par[i]] + 1;
        leaf[par[i]] = false;
    }
    int dmin = n;
    for (int i = 1; i <= n; i++) {
        level[depth[i]]++;
        if (leaf[i]) dmin = min(dmin, depth[i]);
    }

    bitset<MAXK> dp;
    dp[0] = 1;
    int total = 0;
    for (int d = 1; d <= dmin; d++) {
        dp |= dp << level[d];
        total += level[d];
    }
    int z = k;
    while (!dp[z]) z--;                      // biggest reachable sum <= k
    cout << (total - z <= n - k ? dmin : dmin - 1) << "\n";
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t; cin >> t;
    while (t--) f();
}
```
</details>
