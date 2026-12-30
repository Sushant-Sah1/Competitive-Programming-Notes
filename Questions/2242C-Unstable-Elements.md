# Unstable Elements
[2242C](https://codeforces.com/problemset/problem/2242/C) | Rating: 1300 | Status: solved

> [!IMPORTANT]
> **Main object:** the order of the operations can be changed. Do all the deletes first and then all the duplicates, and only the number of deletes is left to try.

<!-- used:start -->
**Used in**
- [Problem Solving / Problem Solving Techniques](../Topics/Problem-Solving/Techniques/Questions.md#put-the-operations-in-one-order): Put the operations in one order
<!-- used:end -->

## Statement
A sorted array. Mark the first element of each block of equal elements. Then either delete all marked ones or duplicate all of them. After any number of operations, how many different arrays of length k are possible?

n, k<=3e5

## Full logic
1. Look at the sizes of the blocks. Delete: every block becomes smaller by 1 (a block of size 0 is gone for ever). Duplicate: every block becomes bigger by 1.
2. A delete and a duplicate cancel each other, if no block has died. So any sequence is the same as: first some deletes, then some duplicates.
3. After d deletes: te = remaining length, siz = number of blocks which are alive.
4. Every duplicate adds siz. So length k is possible if k>=te and (k-te)%siz==0.
5. **Which arrays are different?** The differences between the alive blocks never change. So for the same set of alive blocks and the same length k, it is the same array. So count the different values of siz which work (a set).
6. Try d = 0, 1, 2... till the array is empty. Keep the block sizes in a min priority queue, and pop those with size <=d.

**Example:** 1 1 2 2 3 3 (sizes 2,2,2), k=3. d=1: te=3, siz=3 works. d=2: empty. So 1.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155047): same, deletes first and then duplicates.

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
    ll k;cin>>k;
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    ll c=0,prev=a[0];
    priority_queue<ll,vector<ll>,greater<ll>>pq;
    for(auto i:a){
        if(i==prev){
            c++;
        }else{
            pq.push(c);
            c=1;
            prev=i;
        }
    }
    pq.push(c);
    ll ops=0;
    ll te=n;
    set<ll>st;
    while(te>0){
        if(k>=te){
            ll req=(k-te),siz=pq.size();
            if(req%siz==0){
                st.insert(pq.size());
            }
        }
        ops++;
        te-=pq.size();
        while(!pq.empty()){
            if(pq.top()<=ops){
                pq.pop();
            }else{
                break;
            }
        }
    }
    cout<<st.size()<<endl;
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
