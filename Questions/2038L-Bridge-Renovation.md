# Bridge Renovation
[2038L](https://codeforces.com/problemset/problem/2038/L) | Rating: 1400 | Status: solved

> [!IMPORTANT]
> **Main object:** write down all the useful ways to cut one plank. There are only a few, then write the answer as an expression.

<!-- used:start -->
**Used in**
- [Maths / Expression](../Topics/Maths/Expression/Questions.md#count-how-many-times-each-way-is-used): Count how many times each way is used
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#fix-the-answer-and-write-the-conditions): Fix the answer and write the conditions
<!-- used:end -->

## Statement
Planks have length 60. We need n pieces each of 18, 21 and 25. Pieces can't be joined. Find the least number of planks.

n<=1000

## Full logic
1. Useful ways to cut 60:
    - 21+21+18 = 60 (no waste)
    - 25+25 = 50 (nothing more fits)
    - 18+18+18 = 54
    - 21+25 = 46 (18 doesn't fit anymore)
2. The 25s can only be with 25 or with one more piece, so they use at least n/2 planks. Use 25+25.
3. The 21s: use 21+21+18, two at a time, which also finishes n/2 of the 18s for free.
4. If n is odd, one 25 and one 21 are left. They fit together in one plank.
5. The 18s which are left: n-n/2. Three per plank, so ceil((n-n/2)/3).
6. Total = `2*(n/2) + (n%2) + ceil((n-n/2)/3)`. The first two together are just n.

**Example:** n=1: 21+25 in one, 18 in another. 2. For n=1000: 1000+ceil(500/3) = 1167.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(){
    long long n;cin>>n;
    long long ans=0;
    ans=2*(n/2)+(n%2!=0)+((n-n/2)/3)+((n-n/2)%3!=0);
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    f();
}
```
</details>
