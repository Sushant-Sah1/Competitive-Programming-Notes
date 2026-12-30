# Cobb
[1554B](https://codeforces.com/problemset/problem/1554/B) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** `a|b` can never cross `2*n`. So the OR part can only change the answer by `2*n*k`, and only a few big pairs (i,j) are worth checking.

<!-- used:start -->
**Used in**
- [Bitwise / OR](../Topics/Bitwise/OR/Questions.md#or-has-a-limit-of-2n): OR has a limit of 2n
- [Problem Solving / Pruning Cases](../Topics/Problem-Solving/Pruning/Questions.md#one-part-of-the-expression-has-a-limit): One part of the expression has a limit
<!-- used:end -->

## Statement
Given n numbers and k. Find the maximum of `i*j-k*(a[i]|a[j])` over all pairs i<j.

n<=1e5, k<=100, 0<=a[i]<=n

## How to identify
- n is 1e5 so all pairs is too slow, but k is very small (<=100). A small k like this means something depends on k only.
- the expression has two parts, and one part is much bigger than the other

## Full logic
1. The first part `i*j` goes up to `n*(n-1)`.
2. The second part `k*(a[i]|a[j])` is between 0 and `2*n*k`, because a[i],a[j]<=n means `a[i]|a[j]<=2*n`.
3. The biggest pair (n-1,n) has value at least `n*(n-1)-2*n*k`, even with the worst OR.
4. Any other pair has value at most `i*j`, when its OR is 0.
5. So if `n*(n-1)-i*j>2*n*k` that pair can never win. Skip it.
6. For a fixed i, going j from n to down only makes `i*j` smaller. So at the first bad j we can `break`.
7. For the i's which are too small the loop breaks on the first j, so total work is about n+(2k)*(2k).

## What went wrong
- **WA:** checked only the last k places. It needs about 2k places because the OR limit is 2n and not n. Eg n=4, k=2, a = 4 0 4 1: the last 2 places give 2, but the answer is 6 from the pair (2,4).
- **TLE:** had the correct condition but no `break`, so it still went over all pairs.
- **WA again:** i and j were `int`, so `(i+1)*(j+1)` crossed the int limit for n=1e5. Making them `long long` got AC.

Fixed from the old note: it said to use the pairs with `n*(n-1)-(i*j)>=2*n*k`. It is the opposite, use the pairs with `<=`.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/93321): same idea. It finds directly that i must be at least n-2k, and then checks all pairs in the last 2k places.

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
    long long k;cin>>k;
    vector<long long>a;
    for(long long i=0;i<n;i++){
        long long x;cin>>x;
        a.push_back(x);
    }
    long long maxi=n*(n-1),ans=LLONG_MIN;
    for(long long i=n-1;i>=0;i--){
        for(long long j=n-1;j>=0;j--){
            long long c=(i+1)*(j+1);
            if(maxi-c<=(2*k*n)){
                if(i!=j){
                    ans=max(ans,c-k*(a[i]|a[j]));
                }
            }else{
                break;
            }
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
