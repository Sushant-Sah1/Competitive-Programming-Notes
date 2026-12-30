# Duck Surplus
[2237C](https://codeforces.com/problemset/problem/2237/C) | Rating: 1000 | Status: solved

> [!IMPORTANT]
> **Main object:** to check the order of operations, take 3 elements A>B>C and try both orders. The better one tells the greedy.

<!-- used:start -->
**Used in**
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#try-both-orders-on-3-numbers): Try both orders on 3 numbers
<!-- used:end -->

## Statement
While the array is not sorted: choose a[i]>a[i+1], swap them, and add the new left one to the new right one. (x,y) becomes (y,x+y). Make the final biggest element as small as possible.

n<=2e5

## Full logic
1. Take x>y>z and try both orders:
    - **left first:** (x,y,z) → (y,x+y,z) → (y,z,x+y+z) → (z,y+z,x+y+z)
    - **right first:** (x,y,z) → (x,z,y+z) → (z,x+z,y+z) → (z,y+z,x+y+2z)
2. Right first counts z two times. So go from **left to right**.
3. Then the big one is carried to the right: if a[i-1]>a[i], then a[i] becomes a[i-1]+a[i], and it moves on. Otherwise a[i] is the new one to carry.
4. The answer is the biggest value which is ever carried.

**Example:** 3 2 1. 3>2 → 5, 5>1 → 6. Answer 6.

## What went wrong
Couldn't prove which order is right and lost a lot of time. Trying both orders on 3 numbers is enough to decide.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/154603): same exchange argument.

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
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    ll ans=a[0];
    for(int i=1;i<n;i++){
        if(a[i-1]>a[i]){
            a[i]+=a[i-1];
        }
        ans=max(ans,a[i]);
    }
    cout<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f();
    }
}
```
</details>
