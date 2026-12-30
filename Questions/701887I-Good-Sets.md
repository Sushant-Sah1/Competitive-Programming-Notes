# Sahasransh and Good Sets
[Group contest 701887 I](https://codeforces.com/group/NpnwJNnkjM/contest/701887/problem/I) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** fix the one segment which touches all the others. Then only count how many touch it.

<!-- used:start -->
**Used in**
- [Stack and Set / Intervals](../Topics/Stack-and-Set/Intervals/Questions.md#sort-by-beginning-drop-the-finished-ones): Sort by beginning, drop the finished ones
<!-- used:end -->

## Statement
n segments. A set is good if one of its segments touches all the others. Find the least number of segments to delete so that the rest is good.

n<=2e5

## Full logic
1. Fix the segment [l,r] which touches all. The rest of the set is every segment which touches it. So answer = n - max(count).
2. Sort by the beginning. The ones which touch [l,r] are of two types:
    - they **start before** (earlier in the order) and end at >=l
    - they **start inside**: beginning is in l to r

    ![the example](../images/intervals.png)

3. First type: a min priority queue with the ends of the earlier ones. Pop the ones with end<l, as every later segment starts even further to the right, so they are useless for ever. Count = size of the queue.
4. Second type: upper_bound of r in the sorted beginnings gives the last one that starts <=r. Subtract i.
5. TC = O(n log n).

**Example:** [1,2] [2,3] [3,5] [4,5]. For [2,3]: [1,2] ends at 2>=2, and [3,5] starts at 3<=3. Count 3, answer 1.

<details><summary><b>Code</b> (your code, passes the samples)</summary>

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
    vector<pair<ll,ll>>a;
    for(int i=0;i<n;i++){
        ll u;cin>>u;
        ll v;cin>>v;
        a.push_back({u,v});
    }
    sort(a.begin(),a.end());
    vector<ll>begins;
    for(int i=0;i<n;i++){
        begins.push_back(a[i].first);
    }
    priority_queue<ll,vector<ll>,greater<ll>>pq;
    ll ans=0;
    for(int i=0;i<n;i++){
        auto [l,r]=a[i];
        while(!pq.empty()){
            if(pq.top()<l){
                pq.pop();
            }else{
                break;
            }
        }
        ll up=upper_bound(begins.begin(),begins.end(),r)-begins.begin();
        up--;
        up-=i;
        ll net=1+up;
        net+=(ll)pq.size();
        ans=max(ans,net);
        pq.push(r);
    }
    cout<<(n-ans)<<endl;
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
