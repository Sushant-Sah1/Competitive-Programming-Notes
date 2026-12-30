# Longest Max Min Subsequence
[2001D](https://codeforces.com/problemset/problem/2001/D) | Rating: 1900 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** for each next element, know how far we are allowed to look. The limit is the smallest last occurrence among the unused values.

<!-- used:start -->
**Used in**
- [Greedy / Constructive Algorithms](../Topics/Greedy/Constructive/Questions.md#dont-lose-an-element-for-ever): Don't lose an element for ever
- [Subarrays / Subsequences](../Topics/Subarrays/Subsequences/Questions.md#how-far-can-we-look): How far can we look
<!-- used:end -->

## Statement
Find the longest subsequence with all different elements. If there are many, take the one with: 1st element as big as possible, then 2nd as small as possible, then 3rd as big as possible...

n<=3e5

## Full logic
1. The longest one has every different value once.
2. For the next place, we can take any unused value after the last taken index `cur`. But if we jump past the **last occurrence** of some unused value, that value is lost for ever.
3. So the window is from cur+1 to the smallest last occurrence of all the unused values. Any element in it is safe.

    ![window for the first pick](../images/2001D-1.png)

4. Inside the window: odd places take the **max**, even places take the **min**. If the same value is there many times, take the **leftmost** one, as it leaves more for later.
5. After taking it, mark the value as used. Move the limit to the next unused value (`v` is sorted by last occurrence, `m` points at the current one).
6. **Fast:** two priority queues, one for the max and one for the min. Elements enter when the window grows. Remove from the top if the value is already used or the index is <=cur (lazy deletion).
7. Every element enters once in each. TC = O(n log n).

**Example:** 3 2 1 3 2 1 3 2 1. Last occurrences: 3 at 7, 2 at 8, 1 at 9. Take max 3 (index 1), then min from 2 to 8: 1 (index 3), then 2. Answer 3 1 2.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/132965): same, with two priority queues.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

struct pairv {
    ll val;
    ll idx;
    bool operator<(const pairv& other) const {
        if(val==other.val){ 
            return idx>other.idx;
        }else{
            return val<other.val;
        }
    }
};
void f(){
    long long n;cin>>n;
    vector<ll>a;
    map<ll,ll>mp,idxmp;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
        mp[x]=i;
    }
    ll len=mp.size();
    vector<bool>req(len,true);
    vector<pair<ll,ll>>v;
    for(auto i:mp){
        v.push_back({i.second,i.first});
    }
    sort(v.begin(),v.end());
    for(int i=0;i<v.size();i++){
        idxmp[v[i].second]=i;
    }
    ll m=0,idx=0,cur=-1,c=0;
    vector<ll>ans;
    priority_queue<pairv>pmax;
    priority_queue<pair<ll,ll>,vector<pair<ll,ll>>,greater<pair<ll,ll>>>pmin;
    while(m<v.size()){
        while(idx<=v[m].first){
            pmax.push({a[idx],idx});
            pmin.push({a[idx],idx});
            idx++;
        }
        while(!pmax.empty()){
            auto [v,i]=pmax.top();
            if(!req[idxmp[v]]){
                pmax.pop();
            }else if(i<=cur){
                pmax.pop();
            }else{
                break;
            }
        }
        while(!pmin.empty()){
            auto [v,i]=pmin.top();
            if(!req[idxmp[v]]){
                pmin.pop();
            }else if(i<=cur){
                pmin.pop();
            }else{
                break;
            }
        }
        if(c%2==0){
            auto [val,i]=pmax.top();
            pmax.pop();
            req[idxmp[val]]=false;
            ans.push_back(val);
            cur=i;
        }else{
            auto [val,i]=pmin.top();
            pmin.pop();
            req[idxmp[val]]=false;
            ans.push_back(val);
            cur=i;
        }
        c++;
        while(m<v.size()){
            if(!req[idxmp[v[m].second]]){
                m++;
            }else{
                break;
            }
        }
    }
    cout<<ans.size()<<endl;
    for(auto i:ans){
        cout<<i<<' ';
    }
    cout<<endl;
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
