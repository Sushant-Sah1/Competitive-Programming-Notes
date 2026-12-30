# Valuable Cards
[1992F](https://codeforces.com/problemset/problem/1992/F) | Rating: 1900 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** don't store all the products. Only the divisors of x can ever become x, so store only those.

<!-- used:start -->
**Used in**
- [Maths / Primes and Factors](../Topics/Maths/Primes-and-Factors/Questions.md#only-the-divisors-matter): Only the divisors matter
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#keep-the-better-state): Keep the better state
- [DP / Keep Only the Useful Information](../Topics/DP/Previous-Info/Questions.md#store-only-what-can-still-become-the-answer): Store only what can still become the answer
<!-- used:end -->

## Statement
Cut the array into the least number of segments, so that no segment has a subset with product exactly x. No a[i] is equal to x.

n<=1e5, x<=1e5, a[i]<=2e5

## How to identify
- "is there a subset with product x" needs what could be made before, like subarray sum equal to k with a map
- brute force list of all the products doubles with every element

## Full logic
1. **Greedy:** make each segment as long as possible. Making a segment shorter never helps the next ones, as they only get more elements.
2. So go from left to right and keep all products which can be made in this segment. If x can be made with the new element, start a new segment from it.
3. All products are too many:

![all products](../images/1992F-1.jpg)

4. But if a product doesn't divide x, it can never become x by multiplying more. So keep only the divisors of x. There are at most 128 of them for x<=1e5.

![only the useful ones](../images/1992F-2.jpg)

5. temp[d] = can the divisor d be made in this segment. temp[1]=true.
6. For a new a[i]:
    - doesn't divide x: skip it, it is never useful
    - temp[x/a[i]] is true: x can be made. ans++, clear all the divisors, start with 1 and a[i]
    - else for each divisor j (from **big to small**, so that a[i] is used once): if j%a[i]==0 and temp[j/a[i]], then temp[j]=true
7. Clear only the divisors and not the whole array, otherwise it is 1e5 for every test.
8. TC = O(n*d(x)).

**Example:** x=4, 2 3 6 2 1 2. 2, then 3 and 6 skipped, then 2 makes 4 so cut. New segment with 2, then 1, then 2 makes 4 so cut again. Answer 3.

## What went wrong
Misread the question first. Check what exactly a "bad" segment is before thinking.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/131461): same greedy, and the divisors in a vector and a list. A set is too slow.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

vector<bool>temp(1e5+1,false);
void f(){
    long long n;cin>>n;
    ll x;cin>>x;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll y;cin>>y;
        a.push_back(y);
    }
    vector<ll>d;
    for(ll i=1;i*i<=x;i++){
        if(x%i==0){
            d.push_back(i);
            d.push_back(x/i);
        }
    }
    sort(d.begin(),d.end());
    reverse(d.begin(),d.end());
    temp[1]=true;
    ll ans=1;
    for(int i=0;i<n;i++){
        if(x%a[i]==0){
            if(temp[x/a[i]]){
                ans++;
                for(auto i:d){
                    temp[i]=false;
                }
                temp[1]=true;
                temp[a[i]]=true;
            }else{
                for(auto j:d){
                    if(j%a[i]==0){
                        if(temp[j/a[i]]){
                            temp[j]=true;
                        }
                    }
                }
            }
        }
    }
    for(auto i:d){
        temp[i]=false;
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
