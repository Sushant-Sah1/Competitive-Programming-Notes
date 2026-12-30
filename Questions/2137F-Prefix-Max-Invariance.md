# Prefix Maximum Invariance
[2137F](https://codeforces.com/problemset/problem/2137/F) | Rating: 1900 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** don't solve each subarray. Take one position and count in how many subarrays it can be equal.

<!-- used:start -->
**Used in**
- [Stack and Set / Stack](../Topics/Stack-and-Set/Stack/Questions.md#binary-search-in-the-stack): Binary search in the stack
- [Subarrays / Counting Over All Subarrays](../Topics/Subarrays/Counting-Subarrays/Questions.md#count-for-each-element-how-many-subarrays-it-is-in): Count for each element how many subarrays it is in
<!-- used:end -->

## Statement
For x and y, choose z with the same prefix maximums as x. f = max number of places where z=y. Find the sum of f over all the subarrays of a and b.

n<=2e5

## Full logic
1. Each place is independent, so look at position i in the subarray [l,r]. Can z[i] be b[i]?
2. **a[i]==b[i]:** always. So it counts in all the subarrays which contain i: (i+1)*(n-i) (0 indexed).
3. **Otherwise:** z[i] can be b[i] only if the maximum before i is already >=a[i] (so i doesn't have to make a new max) and >=b[i] (so b[i] doesn't create a bigger one).
4. So the subarray must contain some j<i with a[j]>=max(a[i],b[i]). Take the **last** such j. Then l can be 0 to j, which is j+1 choices, and r has n-i choices. Add (j+1)*(n-i).
5. **Find the last j:** a stack of indices where a is going down (from bottom to top). Pop the ones with a smaller than a[i], since a[i] is later and bigger, they are never needed again.
6. The values in the stack are sorted, so binary search for the last one with a>=max(a[i],b[i]).
7. TC = O(n log n).

**Example:** a = 5 3 1, b = 4 2 1. i=1: max(3,2)=3, last j=0, so 1*(3-1)=2. i=2: equal, 3*1=3. i=0: none. Total 5.

## What went wrong
Popped the stack while comparing with max(a[i],b[i]). It removed elements which later ones still needed. Pop only with a[i], and use binary search for the other one.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/146121): same, adds (last j+1)*(n-i) for each place.

<details><summary><b>Code</b> (your accepted code)</summary>

```cpp
#include <bits/stdc++.h>
#include<ext/pb_ds/assoc_container.hpp>
#include<ext/pb_ds/tree_policy.hpp>
using namespace std;
using namespace __gnu_pbds;
using ll=long long;

typedef tree<long long, null_type, less<long long>, rb_tree_tag, tree_order_statistics_node_update> pbds; // find_by_order, order_of_key

ll lb(vector<ll>&st,vector<ll>&a,ll t){
    // last index in the stack with a>=t
    ll l=0,r=(ll)st.size()-1;
    ll ans=-1;
    while(l<=r){
        ll m=(l+r)/2;
        if(a[st[m]]>=t){
            ans=st[m];
            l=m+1;
        }else{
            r=m-1;
        }
    }
    return ans;
}

void f(){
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
    vector<ll>st;
    ll ans=0;
    for(int i=0;i<n;i++){
        while(!st.empty()){
            if(a[st.back()]>=a[i]){
                break;
            }else{
                st.pop_back();
            }
        }
        if(a[i]==b[i]){
            ans+=(i+1)*(n-i);
        }else{
            ll y=lb(st,a,max(a[i],b[i]));
            ans+=(y+1)*(n-i);
        }
        st.push_back(i);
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
