# Masha and the Garland
[2244E](https://codeforces.com/problemset/problem/2244/E) | Rating: 1400 | Status: solved

> [!IMPORTANT]
> **Main object:** compare with the pattern 0101... Mark the places which differ. Now "alternating" means all the marks are the same, so only the blocks of marks matter.

<!-- used:start -->
**Used in**
- [Subarrays / Counting Over All Subarrays](../Topics/Subarrays/Counting-Subarrays/Questions.md#number-of-blocks-in-a-range): Number of blocks in a range
<!-- used:end -->

## Statement
A binary string. Operation: flip a subsegment. For each query (l,r,k): can s[l..r] be made alternating with at most k operations?

n, q<=2e5

## Full logic
1. fz[i] = does s[i] differ from the pattern 0 1 0 1... The segment is alternating if all its fz are the same (all right, or all wrong which is 1010...).
2. Flipping a subsegment also flips its fz.
3. Now it is: blocks of equal values, make everything the same. Flipping one **inner** block joins it with both its neighbours, so 2 blocks less in one operation.
4. With grs blocks, the least number of operations is **grs/2**.

    ![blocks of the example](../images/2244E-1.png)

5. Number of blocks in l..r = 1 + number of changes inside. Keep a prefix count of changes: `pref[r]-pref[l]+1`.

**Example:** 00110, the pattern is 01010. fz = 0 1 1 0 0. 3 blocks, 3/2 = 1 operation.

## What went wrong
Off by one: used pref[r] in place of pref[r-1]. Decide first if the prefix array is 0 indexed, and check it on one small query.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155197): same.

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
    ll q;cin>>q;
    string s;cin>>s;
    vector<bool>fz(n,false);
    for(int i=0;i<n;i++){
        if(i%2==0){
            if(s[i]=='1'){
                fz[i]=true;
            }
        }else{
            if(s[i]=='0'){
                fz[i]=true;
            }
        }
    }
    vector<ll>pref={1};
    for(int i=1;i<n;i++){
        if(fz[i]==fz[i-1]){
            pref.push_back(pref.back());
        }else{
            pref.push_back(pref.back()+1);
        }
    }
    pref.push_back(pref.back());
    for(int i=0;i<q;i++){
        ll l;cin>>l;
        ll r;cin>>r;
        ll k;cin>>k;
        ll grs=pref[r-1]-pref[l-1]+1;
        ll t=grs/2;
        if(t>k){
            cout<<"No"<<endl;
        }else{
            cout<<"Yes"<<endl;
        }
    }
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
