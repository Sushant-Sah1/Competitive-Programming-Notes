# Base file

On your laptop it reads `input.txt` and writes `output.txt`. On Codeforces those lines are skipped, because `ONLINE_JUDGE` is defined there.

```cpp
#include <bits/stdc++.h>
#include <ext/pb_ds/assoc_container.hpp>
#include <ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll = long long;

void f() {

}

int main() {
#ifndef ONLINE_JUDGE
    freopen("C:/dev/cp/input.txt", "r", stdin);
    freopen("C:/dev/cp/output.txt", "w", stdout);
#endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    ll t; cin >> t;
    while (t--) f();
}
```

The other templates expect these includes and `ll`.
