# Anisphia Wynn Palettia and Good Permutations
[2171E](https://codeforces.com/problemset/problem/2171/E) | Rating: 2000 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** a window of 3 is good if any two of it share a factor. So the pattern `_ x x _ x x` with all x even is always good.

<!-- used:start -->
**Used in**
- [Greedy / Constructive Algorithms](../Topics/Greedy/Constructive/Questions.md#a-pattern-which-is-always-good-in-the-middle): A pattern which is always good in the middle
<!-- used:end -->

## Statement
An index is bad if a[i], a[i+1], a[i+2] are all coprime with each other. Make a permutation of 1 to n with at most 6 bad indices.

n<=2e5

## How to identify
- "at most 6 bad" means a few bad ones at the borders are allowed. So find a pattern which works in the middle

## Full logic
1. Put the numbers in the pattern `_ x x _ x x _ x x`. Each window of 3 has at least two x.
2. If all the x are multiples of the same number, then these two share a factor. So the window is good, and the `_` can be anything.
3. The x places are 2/3 of the array. Even numbers are only 1/2. So use more: first the evens, then the **odd multiples of 3** (1/6 of the numbers). 1/2+1/6 = 2/3, just enough.
4. Everything else (1, 5, 7, 11...) goes in the `_`.

    ![the pattern for n=9](../images/2171E-1.png)

5. Bad windows can only be where the evens change to the multiples of 3, and at the end. So only a few, less than 6.

**In the code:** `mtw` = evens, `mth` = odd multiples of 3. Take two at a time and put them at indices 1,2 then 4,5 ... Then the unused ones fill the empty places.

**Example:** n=9: evens 8 6 | 4 2, threes 9 3. _ 6 8 _ 2 4 _ 3 9 and 1 5 7 in the gaps: 1 6 8 5 2 4 7 3 9.

## What went wrong
Had the correct pattern but **threw it away without proving it wrong**, then spent the time on another idea which was visibly wrong. If the idea was continued with "keep the multiples of the same number together" it was solved.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/148567): same pattern, evens first and then the odd multiples of 3.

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
    vector<bool>v(n,false);
    vector<ll>mtw,mth;
    for(ll i=1;i<=n;i++){
        if(i%2==0){
            mtw.push_back(i);
        }else if(i%3==0){
            mth.push_back(i);
        }
    }
    vector<ll>ans(n,-1);
    ll indx=2;
    while(indx<n && mtw.size()>1){
        ans[indx]=mtw.back();
        v[mtw.back()-1]=true;
        mtw.pop_back();
        ans[indx-1]=mtw.back();
        v[mtw.back()-1]=true;
        mtw.pop_back();
        indx+=3;
    }
    while(indx<n && mth.size()>1){
        ans[indx]=mth.back();
        v[mth.back()-1]=true;
        mth.pop_back();
        ans[indx-1]=mth.back();
        v[mth.back()-1]=true;
        mth.pop_back();
        indx+=3;
    }
    indx=0;
    for(int i=0;i<n;i++){
        if(!v[i]){
            while(indx<n){
                if(ans[indx]==-1){
                    break;
                }
                indx++;
            }
            v[i]=true;
            ans[indx]=(i+1);
        }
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
