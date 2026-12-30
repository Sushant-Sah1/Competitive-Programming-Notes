# Tree Colorings
[2112E](https://codeforces.com/problemset/problem/2112/E) | Rating: 2200 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** ways(v) = product of (ways(child)+2). So the question becomes: write m as a product, using the least nodes.

<!-- used:start -->
**Used in**
- [Maths / Primes and Factors](../Topics/Maths/Primes-and-Factors/Questions.md#only-the-divisors-matter): Only the divisors matter
- [Maths / Combinatorics](../Topics/Maths/Combinatorics/Questions.md#multiply-the-independent-parts): Multiply the independent parts
- [Trees / Tree DFS](../Topics/Trees/DFS/Questions.md#children-multiply): Children multiply
- [Graphs / DP on Graphs and Trees](../Topics/Graphs/DP-on-Graphs/Questions.md#join-the-children): Join the children
<!-- used:end -->

## Statement
Colour a rooted tree with green, blue and yellow. The root is green. Blue and green nodes must be connected without yellow ones, and yellow and green without blue ones. Given m, find the least number of nodes in a tree with exactly m colourings, or -1.

m<=5e5, t<=1e5

## Full logic
1. If a node is blue, its whole subtree must be blue, since it is cut from the root by it. The same for yellow. A green node puts no condition on its children.
2. Let c(v) = colourings of the subtree of v when v is green. A child u can be green (c(u) ways), all blue (1), or all yellow (1). So the child gives **c(u)+2**.
3. Children are independent: c(v) = product of (c(u)+2).

    ![each leaf child gives 3 ways](../images/2112E-1.png)

4. A single node has c=1. So every child gives an odd number, and the product is always odd. **Even m: -1.**
5. **dp over m,** two arrays:
    - dp[i] = least nodes of a tree with c=i (the root is counted)
    - dppropogate[i] = least nodes of a **group of children** whose product is i (their parent is not counted)
6. Transitions:
    - only one child which gives i: it has c=i-2, so dppropogate[i]=dp[i-2]
    - more children: split i=d1*d2, dppropogate[i]=min(dppropogate[d1]+dppropogate[d2])
    - then add the root: dp[i]=1+dppropogate[i]
7. Go over d1 till sqrt(i), only odd ones. All the answers are made once before the tests. TC = O(M*sqrt(M)), and only odd numbers, so it is fast enough.

**Example:** m=9. One child with c=7 needs more nodes. 9=3*3: two leaves, each gives 1+2=3. Nodes = 1+1+1 = 3.

## What went wrong
Used one dp for both the root and the child. The root has c, but a child gives c+2, so they need different arrays.

## Keep in mind
**Technique to remember:** can we use something already made to create something else? Here two groups of children are joined to make a bigger group. It is the same thinking as in [constructive algorithms](../Topics/Greedy/Constructive/Theory.md).

## Editorial
[Tutorial](https://codeforces.com/blog/entry/144148): the same formula. It also makes the list of divisors of all the numbers first, for O(M log M).

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

void f(vector<ll>&dp){
    long long n;cin>>n;
    cout<<dp[n]<<endl;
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
    vector<ll>dp(5*1e5+1,-1);
    vector<ll>dppropogate(5*1e5+1,1e9);
    dp[1]=1;
    dp[3]=2;
    dppropogate[3]=1;
    for(ll i=5;i<=5*1e5;i+=2){
        dppropogate[i]=dp[i-2];
        for(ll j=3;j*j<=i;j+=2){
            if((i%j==0)){
                ll d1=j,d2=(i/j);
                if(d1%2==1 && d2%2==1){
                    dppropogate[i]=min(dppropogate[i],dppropogate[d1]+dppropogate[d2]);
                }
            }
        }
        dp[i]=1+dppropogate[i];
    }
    for(int i=0;i<k;i++){
        f(dp);
    }
}
```
</details>
