# Goods on the Shelf
[2233D](https://codeforces.com/problemset/problem/2233/D) | Rating: 1900 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** too many arrangements can work. So take the finished array and see what one swap can do to it.

<!-- used:start -->
**Used in**
- [Problem Solving / Problem Solving Techniques](../Topics/Problem-Solving/Techniques/Questions.md#start-from-the-finished-state): Start from the finished state
<!-- used:end -->

## Statement
With at most 1 swap, can all equal elements be in one continuous segment?

n<=2e5

## How to identify
Listing the arrays which can be fixed (bcbc, bcbcb, bcbcbc...) never ends. The finished array has only one form, so start from there.

## Full logic
1. In the finished array each value is one segment. Do one swap on it: a value can become at most 3 segments (a hole in the middle, and the moved one somewhere else).
2. So count the segments of every value:
    - some value has more than 3: No
    - all have 1: already done, Yes
    - otherwise take any value e with 2 or 3 segments. The swap **must** fix e
3. To fix e, one of its elements which is away from the main body has to move next to the main body. The one which moves is at an end: the first e or the last e.
4. Where it can go: the places just before and just after each segment of e. In `...^||||^..^|||^...` they are the `^`.
5. So there are 2 elements to move and at most 6 places. That is at most 12 swaps. Do each one and check the whole array in O(n log n).
6. **Check:** go through the array, every time a new segment starts its value must not have been seen before. Then swap back.

**Example:** 1 2 1 2 2. Segments: 1→2, 2→2. Take e=1, places: index 1 (after the first) and also around the second. Move the last 1 to index 1: 1 1 2 2 2. Yes.

## What went wrong
- **in contest, 3 WA on test 2:** was looking at all the arrangements that can work, like bcbc, bcbcb, bcbcbc, axa. Too many cases, too complex code
- **after contest, WA on test 3:** stored the place on the left only for the first segment. It is needed for every segment

## Keep in mind
If you get too many cases from one side, try solving from the other end.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/154371): same idea, it tries every pair of places around the segments.

<details><summary><b>Code</b> (your accepted code, debug lines removed)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

bool func(ll findx,ll sindx,vector<ll>&a){
    ll n=a.size();
    if(!(sindx>=0 && sindx<n)){
        return false;
    }
    swap(a[sindx],a[findx]);
    map<ll,ll>mp;
    mp[a[0]]++;
    for(int i=1;i<n;i++){
        if(a[i]!=a[i-1]){
            if(mp[a[i]]>0){
                swap(a[sindx],a[findx]);
                return false;
            }
            mp[a[i]]++;
        }
    }
    swap(a[sindx],a[findx]);
    return true;
}

void f(){
    long long n;cin>>n;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    vector<vector<ll>>v;
    ll prev=0,cur=a[0];
    for(auto i:a){
        if(cur==i){
            prev++;
        }else{
            v.push_back({cur,prev});
            prev=1;
            cur=i;
        }
    }
    v.push_back({cur,prev});
    map<ll,ll>mp;
    for(auto i:v){
        mp[i[0]]++;
    }
    ll e=-1;
    for(auto i:mp){
        if(i.second>3){
            cout<<"No"<<endl;
            return;
        }else if(i.second==3 || i.second==2){
            e=i.first;
        }
    }
    if(e==-1){
        cout<<"Yes"<<endl;
        return;
    }
    vector<ll>indx;
    ll c=0;
    for(auto i:v){
        if(i[0]==e){
            indx.push_back(c-1);
            c+=i[1];
            indx.push_back(c);
        }else{
            c+=i[1];
        }
    }
    for(int i=0;i<indx.size();i++){
        if(func(indx[0]+1,indx[i],a)){
            cout<<"Yes"<<endl;
            return;
        }
    }
    for(int i=0;i<indx.size();i++){
        if(func(indx.back()-1,indx[i],a)){
            cout<<"Yes"<<endl;
            return;
        }
    }
    cout<<"No"<<endl;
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
