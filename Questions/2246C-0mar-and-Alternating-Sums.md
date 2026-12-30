# 0mar and Alternating Sums
[2246C](https://codeforces.com/problemset/problem/2246/C) | Rating: 1400 | Status: solved

> [!IMPORTANT]
> **Main object:** the array is sorted, so the sum breaks into pairs which can never cancel each other. Then only even or odd counts matter, and that is 2^(c-1) ways.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#even-or-odd-number-of-copies): Even or odd number of copies
- [Subarrays / Subsequences](../Topics/Subarrays/Subsequences/Questions.md#count-by-copies): Count by copies
<!-- used:end -->

## Statement
A non-decreasing array where each element is -1 or positive. Count the subsequences with b1-b2+b3-b4... = 0, including the empty one. Mod 1e9+7.

n<=2e5

## Full logic
1. **Without -1:** group the sum as (b1-b2)+(b3-b4)+... The array is non-decreasing, so every bracket is <=0. The total is 0 only if every bracket is 0, so b1=b2, b3=b4... (an odd length leaves a positive one at the end, not possible)
2. This means an **even count of every value** is taken. For a value with c copies, the subsets with even size are 2^(c-1). Multiply for all values.
3. **An even count of -1:** they cancel among themselves, the same as above.
4. **An odd count of -1:** they leave -1, and the signs after it are flipped: (-b1+b2)+(-b3+b4)+... = 1. Every bracket is >=0, so exactly one bracket is 1 and all the others are 0.
5. So one pair is (x,x+1): x and x+1 are both taken an odd number of times, and all the others an even number of times.
6. Subsets with odd size are also 2^(c-1). So each such pair x,x+1 gives the same product again.
7. Answer = product * (1 + number of values x where both x and x+1 are in the array). The second part only if there is a -1. Only positive ones count for the pairs.

**Example:** -1 1 1 2 3. Product = 2^0*2^1*2^0*2^0 = 2. Pairs: (1,2), (2,3). Answer 2*(1+2) = 6.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155143): same.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

long long binpow(long long a, long long b, long long m) {
    a %= m;
    long long res = 1;
    while (b > 0) {
        if (b & 1)
            res = res * a % m;
        a = a * a % m;
        b >>= 1;
    }
    return res;
}

void f(){
    long long n;cin>>n;
    vector<ll>a;
    map<ll,ll>mp;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
        mp[x]++;
    }
    vector<pair<ll,ll>>v;
    for(auto i:mp){
        v.push_back(i);
    }
    ll mod=1e9+7;
    ll prod=1;
    for(int i=0;i<v.size();i++){
        prod=(prod*binpow(2,v[i].second-1,mod))%mod;
    }
    ll t=1;
    if(v[0].first==-1){
        for(int i=2;i<v.size();i++){
            if(v[i].first-1==v[i-1].first){
                t++;
            }
        }
    }
    ll ans=(t*prod)%mod;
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
