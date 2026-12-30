# Stepan and Permutation
[2244C](https://codeforces.com/problemset/problem/2244/C) | Rating: 1100 | Status: solved

> [!IMPORTANT]
> **Main object:** steps of x and y together can move by any multiple of gcd(x,y), and nothing else.

<!-- used:start -->
**Used in**
- [Maths / GCD](../Topics/Maths/GCD/Questions.md#reach-by-steps-of-x-and-y): Reach by steps of x and y
<!-- used:end -->

## Statement
A permutation. You can swap positions i and j if |i-j| is x or y. Can it be sorted?

x+y<=n<=2e5

## Full logic
1. With steps +x, -x, +y, -y the distance moved is always a multiple of g=gcd(x,y).
2. And since x+y<=n there is enough space, so every multiple of g can be reached without going outside. So positions i and j are connected if (i-j)%g==0.
3. Inside a connected group, with swaps on the connections any arrangement is possible.
4. The value p[i] has to go to position p[i]. So for every i check that `abs(p[i]-i)%g==0`.

**Example:** x=2, y=4, g=2. 2 1 4 3 6 5: value 2 is at position 1, the difference is 1, not a multiple of 2. No.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155197): same, positions with the same remainder mod gcd(x,y) are connected.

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
    ll x;cin>>x;
    ll y;cin>>y;
    vector<ll>a;
    ll num=gcd(x,y);
    bool tr=true;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        ll req=abs(x-(i+1));
        if(req%num!=0){
            tr=false;
        }
    }
    cout<<((tr)?"Yes":"No")<<endl;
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
