# Abhinav's Lost Array
[Group contest 696453 G](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/G) | Rating: - | Status: from your code

> [!IMPORTANT]
> **Main object:** too many cases become only 3 when you look at the remainder mod 3. Then go place by place and count ways.

<!-- used:start -->
**Used in**
- [Maths / Modulo and Remainders](../Topics/Maths/Modulo/Questions.md#only-the-remainder-matters): Only the remainder matters
- [DP / DP Basics](../Topics/DP/Basics/Questions.md#only-a-few-cases-are-really-possible): Only a few cases are really possible
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#boil-many-cases-down-to-a-few-remainders): Boil many cases down to a few remainders
<!-- used:end -->

## Statement
Count the arrays of size n where every element is in [l,r] and the sum is divisible by 3.

n<=2e5, r<=1e9, answer mod 1e9+7

## How to identify
- r is 1e9 so we can't try the values, but only the remainder of the sum matters
- when many cases can be boiled down to a few (0,1,2 here), think of dp

## Full logic
1. Count how many numbers in [l,r] have remainder 0, 1 and 2: c0, c1, c2. Every 3 numbers in a row have one of each, so all get (r-l+1)/3. The last one or two are checked one by one.
2. dp[i][j] = number of arrays of size i whose sum has remainder j. dp[0][0]=1 (empty array).
3. From remainder j, put a number with remainder t in the next place. There are c_t choices, and the new remainder is (j+t)%3.
4. Do this n times. Answer is dp[n][0].

**Why no need to multiply for permutations:** we fill place by place, and every place tries all the remainders. So [1,2] and [2,1] are already counted separately.

**Example:** n=2, l=1, r=3. c = 1,1,1. After 1 place dp = 1,1,1. After 2 places dp[0] = 1+1+1 = 3, which are [1,2], [2,1], [3,3].

## What went wrong
First tried to count directly: x elements as triplets, y as doubles, z as singles, and then their permutations for each length. It became way too complex. When counting by formula gets this messy, check if a small dp state is enough.

<details><summary><b>Code</b> (your code, passes the samples and a brute force)</summary>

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
    ll l;cin>>l;
    ll r;cin>>r;
    ll mod=1e9+7;
    ll par=(r-l+1)/3;
    ll c0=par,c1=par,c2=par;
    for(ll i=(l+3*par);i<=r;i++){
        if(i%3==0){
            c0++;
        }else if(i%3==1){
            c1++;
        }else{
            c2++;
        }
    }
    vector<vector<ll>>dp(n+1,vector<ll>(3,0));
    dp[0][0]=1;
    for(ll i=1;i<=n;i++){
        for(int j=0;j<3;j++){
            dp[i][(j+1)%3]=(dp[i][(j+1)%3]+(dp[i-1][j]*(c1))%mod)%mod;
            dp[i][(j+2)%3]=((dp[i][(j+2)%3]+(dp[i-1][j]*(c2))%mod))%mod;
            dp[i][(j+3)%3]=(dp[i][(j+3)%3]+(dp[i-1][j]*(c0))%mod)%mod;
        }
    }
    cout<<dp[n][0]<<endl;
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
