# Precision Alignment
[2275D](https://codeforces.com/problemset/problem/2275/D) | Rating: 1300 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** "maximise the minimum" with a limited number of actions: search the minimum, and find the cost of each lab for it.

<!-- used:start -->
**Used in**
- [Binary Search / Binary Search on the Answer](../Topics/Binary-Search/On-Answer/Questions.md#maximise-the-minimum-with-a-limited-cost): Maximise the minimum with a limited cost
<!-- used:end -->

## Statement
Each lab has a, b, c. One action on a lab is one of: c += sign(a-b), b += sign(a-c), a += sign(b-c). At most k actions in total. Maximise the least value of a+b+c among the labs.

n<=2e5, k<=1e18

(There are no fractions here, even though the name says precision.)

## Full logic
1. If every lab can reach a sum m, then a smaller m is also possible. So **binary search on m**.
2. Cost for one lab with sum S to reach m (if S>=m it is 0):
    - **a==b and b==c:** all signs are 0, it can never change. Impossible if m>S.
    - **a>b or a>c or b>c:** some action gives +1. After adding, the difference becomes only bigger, so we can add for ever. Cost m-S.
    - **otherwise (a<=b<=c, not all equal):** only -1 is possible at first. Subtract till one of the inequalities is flipped: e = min(b-a,c-b)+1 actions. Now add for ever. The sum went down by e, so e more are needed. Cost **(m-S)+2e**.
3. Add the costs. If it is more than k then m is not possible.
4. The search range: l = least sum (always possible), r = l+k (can't get more than this with k actions).

**Example:** 1 2 3, sum 6. a<=b<=c, e = min(1,1)+1 = 2. To reach 7 it costs 1+4 = 5.

## What went wrong
6 WAs before AC. The search range was very big, so the total cost crossed the long long limit. Fixed with a small range (l to l+k) and by stopping as soon as t>k.

## Keep in mind
In a check function, break as soon as the total crosses the limit. It saves time and also stops the overflow.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/157528): same three types.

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
    ll k;cin>>k;
    vector<vector<ll>>labs;
    ll l=LLONG_MAX,r=LLONG_MAX;
    for(int i=0;i<n;i++){
        ll a;cin>>a;
        ll b;cin>>b;
        ll c;cin>>c;
        if(a>b || a>c || b>c){
            labs.push_back({a+b+c,1});
        }else if(a==b && b==c){
            labs.push_back({a+b+c,0});
        }else{
            labs.push_back({a+b+c,-1,1+min(b-a,min(c-a,c-b))});
        }
        l=min(l,a+b+c);
    }
    r=l+k;
    ll ans=l;
    while(l<=r){
        ll m=(l+r)/2;
        ll t=0;
        bool tr=true;
        for(auto i:labs){
            if(i[1]==1){
                if(m>i[0]){
                    t+=(m-i[0]);
                }
            }else if(i[1]==0){
                if(m>i[0]){
                    tr=false;
                }
            }else{
                if(m>i[0]){
                    t+=(m-i[0])+2*i[2];
                }
            }
            if(t>k){
                tr=false;
                break;
            }
        }
        if(t>k){
            tr=false;
        }
        if(!tr){
            r=m-1;
        }else{
            l=m+1;
            ans=max(ans,m);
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
