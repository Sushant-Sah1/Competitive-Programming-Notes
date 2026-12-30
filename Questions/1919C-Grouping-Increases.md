# Grouping Increases
[1919C](https://codeforces.com/problemset/problem/1919/C) | Rating: 1400 | Status: solved

> [!IMPORTANT]
> **Main object:** only the last elements of the two groups matter. And a bigger last element is never worse, so keep it as long as possible.

<!-- used:start -->
**Used in**
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#keep-the-better-state): Keep the better state
<!-- used:end -->

## Statement
Split the array into two subsequences s and t. Penalty of each = number of places where an element is smaller than the next one. Find the least total penalty.

n<=2e5

## Full logic
1. When a new element a comes, only the last element of s and of t decides if there is a penalty. Call the smaller one x and the bigger one y (empty = infinity).
2. Three cases:
    - **a<=x:** both are free. Put it on **x**, and keep the big y for later.
    - **x<a<=y:** only y is free. Put it on y.
    - **a>y:** both cost 1. Put it on **x** again, and keep the big y.
3. **Why a bigger last element is never worse:** everything which is free on a smaller one is also free on a bigger one. And after one element is put on it, the old value is gone.
4. **Why taking the free one in case 2 is right:** a bad last element can cost at most 1 extra later, because it is used only once. Paying 1 now saves at most 1 later, so it can't be better.

**Example:** 3 1 5 2 4.

| a | case | last ones after | pay |
|---|---|---|---|
| 3 | a<=x | 3, inf | 0 |
| 1 | a<=x | 1, inf | 0 |
| 5 | x<a<=y | 1, 5 | 0 |
| 2 | x<a<=y | 1, 2 | 0 |
| 4 | a>y | 2, 4 | 1 |

Total 1.

## What went wrong
WA with other choices in the cases, like putting a on y when both are free. That wastes the bigger one. Write all three cases and check each one with a small example.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/124220): same greedy.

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
    ll ans=0;
    ll s=LLONG_MAX,t=LLONG_MAX;
    for(auto i:a){
        if(s>=i && t>=i){
            if(s>t){
                t=i;
            }else{
                s=i;
            }
        }else if(s>=i && t<i){
            s=i;
        }else if(t>=i && s<i){
            t=i;
        }else{
            ans++;
            if(s>t){
                t=i;
            }else{
                s=i;
            }
        }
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
