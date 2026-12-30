# Sakura Adachi and Optimal Sequences
[2171G](https://codeforces.com/problemset/problem/2171/G) | Rating: 2000 | Status: solved

> [!IMPORTANT]
> **Main object:** go backwards from b: halve everything. The bits of b tell where the additions are. And when mod is small, a factorial of a number >= mod is 0.

<!-- used:start -->
**Used in**
- [Maths / Modulo and Remainders](../Topics/Maths/Modulo/Questions.md#factorial-of-a-number--mod-is-0): Factorial of a number >= mod is 0
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#same-things-in-a-line): Same things in a line
- [Problem Solving / Problem Solving Techniques](../Topics/Problem-Solving/Techniques/Questions.md#put-the-operations-in-one-order): Put the operations in one order
<!-- used:end -->

## Statement
In one operation add 1 to one a[i], or double all the elements. Find the least number of operations to turn a into b, and in how many ways it can be done with that many. Mod 1e6+3.

a[i]<=b[i]<=1e6, n<=2e5

## How to identify
- doubling makes everything big fast, so do as many as possible
- the mod is 1e6+3 and not 1e9+7. The number of additions can be bigger than it, so be careful with factorials

## Full logic
1. **How many doublings:** a[i] can be doubled while it is still <=b[i]. All elements are doubled together, so mini = the least of these over all i.
2. **Go backwards** from b. Undoing a doubling needs all the numbers to be even. If b[i] is odd, there must be one addition just after that doubling. So subtract 1 from the odd ones and halve all.
3. Adding before a doubling is worth 2 after it, so adding as early as possible is the best. That is why after the last doubling only the odd bit is added.
4. In this step `num` elements were odd, so num additions. They are on different elements and can be in any order: num! ways.
5. After mini steps back, the rest is b[i]-a[i] simple additions before the first doubling. Total D = sum of these. The order matters but the ones of the same i are the same: D!/product((b[i]-a[i])!).
6. x = mini + all the additions. It isn't taken mod.
7. ways = product of all of them. The groups are separated by the doublings, so just multiply.
8. **If D>=1e6+3, D! has the mod itself as a factor, so it is 0.** Print 0 directly. This also keeps the fact array small. The denominator is never 0, as each b[i]-a[i]<mod.

**Example:** a = 1 1, b = 4 3. mini=1 (1*2<=3). Back: 3 is odd so one addition, 1! = 1. Now b = 2 1. Left: 1 and 0, D=1, 1 way. x = 1+1+1 = 3, ways 1.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/148567): same.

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

void f(vector<ll>&fact){
    long long n;cin>>n;
    vector<ll>a,b;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        b.push_back(x);
    }
    long long mini=LLONG_MAX,t,c=0;
    for(int i=0;i<n;i++){
        t=a[i];
        c=0;
        while(2*t<=b[i]){
            c++;
            t=t*2;
        }
        mini=min(mini,c);
    }
    ll mod=1e6+3;
    ll ans=1;
    ll tc=mini; 
    for(int i=0;i<mini;i++){
        ll num=0;
        for(int j=0;j<n;j++){
            if(b[j]%2==1){
                b[j]--;
                num++;
            }
            b[j]=b[j]/2;
        }
        tc=tc+num;
        ans=(ans*fact[num])%mod;
    }
    ll num=0,den=1;
    for(int i=0;i<n;i++){
        tc+=(b[i]-a[i]);
    }
    for(int i=0;i<n;i++){
        num+=b[i]-a[i];
        if(num>=mod){
            cout<<tc<<' '<<0<<endl;
            return;
        }
        den=(den*fact[b[i]-a[i]])%mod;
    }
    num=(fact[num]*binpow(den,mod-2,mod))%mod;
    ans=(ans*num)%mod;
    cout<<tc<<' '<<ans<<endl;
}

int main(){ 
   #ifndef ONLINE_JUDGE
       freopen("C:/dev/cp/input.txt", "r", stdin);
       freopen("C:/dev/cp/output.txt", "w", stdout);
   #endif
    ios_base::sync_with_stdio(false);
    cin.tie(NULL);
        ll mod=1e6+3;
    vector<ll>fact(1e6+4,1);
    for(ll i=1;i<=1e6+3;i++){
        fact[i]=(i*fact[i-1])%mod;
    }
    long long k;
    cin>>k;
    for(int i=0;i<k;i++){
        f(fact);
    }
}
```
</details>
