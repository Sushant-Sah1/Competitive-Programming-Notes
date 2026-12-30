# Parabola Independence
[2195F](https://codeforces.com/problemset/problem/2195/F) | Rating: 2000 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** two parabolas which never meet means one is always above the other. "Above" gives an order, so sort and find the longest chain through each one.

<!-- used:start -->
**Used in**
- [Maths / Precision](../Topics/Maths/Precision/Questions.md#compare-fractions-as-pairs): Compare fractions as pairs
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#the-same-lis-with-another-condition): The same LIS with another condition
- [DP / Longest Increasing Subsequence](../Topics/DP/LIS/Questions.md#from-both-sides): From both sides
<!-- used:end -->

## Statement
n parabolas a*x*x+b*x+c. Two are independent if they never meet. For each parabola, find the size of the biggest group which contains it and where every pair is independent.

n<=3000, a, b, c till 1e6, a is not 0

## Full logic
1. f and g never meet means f-g is never 0. So f-g is always positive or always negative, one is above the other.
2. If f is above g and g is above h, then f is above h. So a group where everyone is independent is just a **chain** from bottom to top.
3. **Which pairs are independent:** take the difference (a, b, c) of both.
    - b*b-4*a*c<0: no root, never meet
    - a==0 and b==0: only c is different, one is shifted up, never meet
4. **Sort so that a lower one is always before.** Then it becomes LIS.
    - different sign of a: the one opening down has to be below, so a<0 comes first
    - same sign: compare the vertex, which is at height (4ac-b*b)/(4a). If f is below g then the vertex of f is also lower.

    ![one is always below the other](../images/2195F-1.png)

5. The height is a fraction, so don't divide. Compare by cross multiplying: `other.a*(b*b-4*a*c)>a*(other.b*other.b-4*other.a*other.c)`. As both a have the same sign, the product is positive and the side doesn't flip.
6. dpl[i] = longest chain ending at i (LIS from the left), dpr[i] = longest chain starting at i. Answer for i = dpl[i]+dpr[i]-1, as i is counted twice.
7. TC = O(n^2). The largest product is about 1e6*5e12=5e18, which still fits in long long.

**Example:** x²+2x-1, -3x²-3, -x²+4x-5, x²+2x-4. The chain third, fourth, first has 3. The second one only fits with the first. Answers 3 2 3 3.

## What went wrong
Sorted only by the vertex at first, and forgot that the sign of a matters. One opening down with a high vertex can't be above one which opens up.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/151174): same idea. "Above" makes a directed graph without cycles, and the answer is the longest path through each node.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

struct para{
    ll a,b,c,indx;
    bool operator<(const para& other){
        if(a*other.a<0){
            return a<other.a;
        }
        return (other.a*((b*b)-(4*a*c)))>(a*(((other.b)*(other.b))-(4*(other.a)*(other.c))));
    }
};
void f(){
    long long n;cin>>n;
    vector<para>v;
    for(int i=0;i<n;i++){
        ll a;cin>>a;
        ll b;cin>>b;
        ll c;cin>>c;
        v.push_back({a,b,c,i});
    }
    sort(v.begin(),v.end());
    vector<ll>dpl(n,1);
    for(int i=0;i<n;i++){
        ll ans=0;
        for(int j=0;j<i;j++){
            ll b=(v[i].b-v[j].b);
            ll c=(v[i].c-v[j].c);
            ll a=(v[i].a-v[j].a);
            if((b*b-4*a*c)<0 || (b==0 && a==0)){
                ans=max(ans,dpl[j]);
            }
        }
        dpl[i]+=ans;
    }
    vector<ll>dpr(n,1);
    for(int i=n-1;i>=0;i--){
        ll ans=0;
        for(int j=n-1;j>i;j--){
            ll b=(v[i].b-v[j].b);
            ll c=(v[i].c-v[j].c);
            ll a=(v[i].a-v[j].a);
            if((b*b-4*a*c)<0 || (b==0 && a==0)){
                ans=max(ans,dpr[j]);
            }
        }
        dpr[i]+=ans;
    }
    vector<ll>ans(n);
    for(int i=0;i<n;i++){
        ans[v[i].indx]=dpr[i]+dpl[i]-1;
    }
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
