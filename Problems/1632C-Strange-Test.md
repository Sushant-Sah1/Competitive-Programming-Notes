# Strange Test
[1632C](https://codeforces.com/problemset/problem/1632/C) | Rating: 1600 | Status: solved | `#expression` `#bits`

**Topics**
- [Expression](../Topics/Expression.md): write the total cost as a formula, drop the constant, minimise the rest
- [Bits](../Topics/Bits.md): build the best B bit by bit from the highest bit; submask and supermask checks

## Problem
Given a < b. Operations: `a++`, `b++`, `a = a | b`. Fewest operations to make them equal. b <= 1e6, sum of b <= 1e6.

## Logic flow
1. Without OR the cost is `b - a`.
2. After an OR, `a >= b`, so only `b++` is useful. OR is used at most once.
3. Say we first raise `a` to `A` and `b` to `B`, then OR, then raise `B` up to `A|B`:

   cost = (A-a) + (B-b) + 1 + ((A|B) - B) = **A + (A|B)** + (1 - a - b)
4. `1 - a - b` is constant, so minimise `A + (A|B)`.
5. Try every `A` from `a` to `b`. For each, build the smallest useful `B >= b` from the highest bit:

| bit of A | bit of b | bit of B |
|---|---|---|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 1 | 1 |
| 1 | 0 | 1, then stop (B is already bigger than b) |

## Shorter way, O(b)
You never need to raise both. The answer is the smallest of:
- `b - a`
- raise only `a` until it is a submask of `b`: `(A - a) + 1`, check `(A & b) == A`
- raise only `b` until it contains all bits of `a`: `(B - b) + 1`, check `(a & B) == a`

## What went wrong
2 WAs on test 2: compared only the low bits of `a` and `b`, without raising them first. For a = 4, b = 6 that gives 2, but one OR is enough (4 | 6 = 6).

## Keep in mind
In the third case the check is `(a & B) == a`. The old note had `(i & b) == i` for both loops, which is wrong.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/99442): same formula and the same bit table. Its bonus says that only `A = a` or `B = b` is needed, which is the shorter way above.

<details><summary><b>Code 1</b> (your accepted solution, shortened)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;
using ll = long long;

void f() {
    ll a, b; cin >> a >> b;
    ll ans = b - a;
    for (ll A = a; A <= b; A++) {
        ll B = 0;
        for (int j = 21; j >= 0; j--) {
            bool x = (A >> j) & 1, y = (b >> j) & 1;
            if (x || y) B |= 1LL << j;
            if (x && !y) break;
        }
        ans = min(ans, A + (A | B) + 1 - a - b);
    }
    cout << ans << "\n";
}

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t; cin >> t;
    while (t--) f();
}
```
</details>

<details><summary><b>Code 2</b> (shorter way, checked against code 1 and brute force)</summary>

```cpp
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    int t; cin >> t;
    while (t--) {
        int a, b; cin >> a >> b;
        int A = a, B = b;
        while ((A & b) != A) A++;            // stops at b at the latest
        while ((a & B) != a) B++;            // stops before 2b
        cout << min({b - a, A - a + 1, B - b + 1}) << "\n";
    }
}
```
</details>
