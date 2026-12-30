# Even String
[2086D](https://codeforces.com/problemset/problem/2086/D) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** count the ways to choose which letters go to the even places (counting knapsack). The number of arrangements is the same for every choice, so just multiply.

<!-- used:start -->
**Used in**
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#same-things-in-a-line): Same things in a line
- [DP / Counting Ways (Knapsack)](../Topics/DP/Counting/Questions.md#ways-with-it--ways-without-it): Ways with it + ways without it
<!-- used:end -->

## Statement
c[i] is how many times the i-th letter must be used. Count the strings where equal letters are always at even distance from each other.

sum of c<=5e5, answer mod 998244353

## How to identify
- even distance means all the copies of a letter are on odd places, or all are on even places
- so each letter is "take it for one side or not", and the total of a side is fixed. That is subset sum with count of ways.

## Full logic
1. Let sum = total letters. One side has `tar=sum/2` places and the other has `sum-tar`.
2. **Choose the letters:** pick letters whose counts add up to exactly tar. Number of ways = dp[tar] from counting knapsack.
3. **Arrange them:** arrangements of one side = (places)!/(product of c[i]! of its letters).
4. Multiply both sides: `tar!*(sum-tar)!/(product of all c[i]!)`. Every letter is on one of the sides, so this value is the same for every choice.
5. Answer = dp[tar] * that value. For division use binpow (inverse), as mod is prime.

Skip the letters with c[i]=0. Otherwise they would be counted as both taken and not taken, which doubles the ways.

dp needs no mod: there are only 26 letters, so ways<=2^26.

**Example:** a=2, b=1, k=1. sum=4, tar=2. Ways to make 2: {a} or {b,k}, so 2. Arrangements = 2!*2!/(2!*1!*1!) = 2. Answer 4.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/141425): same idea.

<details><summary><b>Code</b> (your accepted code, with binpow from the templates)</summary>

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

void f(vector<ll>&fact){
    long long mod=998244353;
    vector<long long>c;
    long long sum=0,fpod=1;
    for(int i=0;i<26;i++){
        long long x;cin>>x;
        c.push_back(x);
        sum+=x;
        fpod=(fpod*fact[x])%mod;
    }
    long long tar=sum/2;
    long long config=(fact[tar]*fact[(sum-tar)])%mod;
    config=(config*binpow(fpod,mod-2,mod))%mod;
    vector<long long>dp(tar+1,0);
    dp[0]=1;
    for(int i=0;i<26;i++){
        if(c[i]>0){
            for(int j=tar;j>=c[i];j--){
                dp[j]+=dp[j-c[i]];
            }
        }
    }
    cout<<((dp[tar]*config)%mod)<<endl;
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
    long long mod=998244353;
    vector<ll>fact={1};
    for(ll i=1;i<=500000;i++){
        fact.push_back((fact[i-1]*i)%mod);
    }
    for(int i=0;i<k;i++){
        f(fact);
    }
}
```
</details>
