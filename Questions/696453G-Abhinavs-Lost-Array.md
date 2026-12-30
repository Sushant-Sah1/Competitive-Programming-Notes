# Abhinav's Lost Array
[Group contest 696453 G](https://codeforces.com/group/NpnwJNnkjM/contest/696453/problem/G) | Rating: - | Status: not submitted

> [!IMPORTANT]
> **Main object:** too many cases become only 3 when you look at the remainder mod 3. Then go place by place and count ways.

<!-- used:start -->
**Used in**
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#boil-many-cases-down-to-a-few-remainders): Boil many cases down to a few remainders
<!-- used:end -->

## Statement
Count the arrays of size n where every element is in [l,r] and the sum is divisible by 3.

n<=2e5, r<=1e9, answer mod 1e9+7

## How to identify
- r is 1e9 so we can't try the values, but only the remainder of the sum matters
- when many cases can be boiled down to a few (0,1,2 here), think of dp

## Full logic
1. Count how many numbers in [l,r] have remainder 0, 1 and 2. Call it cnt[0], cnt[1], cnt[2].
2. dp[j] = number of arrays till the current place whose sum has remainder j. Start with dp[0]=1 (empty array).
3. For the next place pick remainder t. There are cnt[t] numbers for it, and the previous sum must have remainder (j-t+3)%3:
    - `cur[j]+=dp[(j-t+3)%3]*cnt[t]`
4. Do this n times. Answer is dp[0].

**Why no need to multiply for permutations:** we fill place by place, and every place tries all the remainders. So [1,2] and [2,1] are already counted separately.

**Example:** n=2, l=1, r=3. cnt = 1,1,1. After 1 place dp = 1,1,1. After 2 places dp[0] = 1+1+1 = 3, which are [1,2], [2,1], [3,3].

## What went wrong
First tried to count directly: x elements as triplets, y as doubles, z as singles, and then their permutations for each length. It became way too complex. When counting by formula gets this messy, check if a small dp state is enough.

<details><summary><b>Code</b> (written from your logic, passes the samples and a brute force, not submitted)</summary>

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
    vector<ll>cnt(3,0);
    for(int i=0;i<3;i++){
        // (numbers from 0 to r) - (numbers from 0 to l-1) having remainder i
        cnt[i]=(r+3-i)/3-(l-1+3-i)/3;
    }
    vector<ll>dp(3,0);
    dp[0]=1;
    for(int i=0;i<n;i++){
        vector<ll>cur(3,0);
        for(int j=0;j<3;j++){
            for(int t=0;t<3;t++){
                cur[j]=(cur[j]+dp[(j-t+3)%3]*cnt[t])%mod;
            }
        }
        dp=cur;
    }
    cout<<dp[0]<<endl;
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
