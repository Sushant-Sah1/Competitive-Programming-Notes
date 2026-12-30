# Predominant Frequency Division
[2242B](https://codeforces.com/problemset/problem/2242/B) | Rating: 1000 | Status: solved

> [!IMPORTANT]
> **Main object:** the last part can be anything, so finish the first two parts as early as possible. Turn the conditions into +1 and -1.

<!-- used:start -->
**Used in**
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#take-the-earliest-possible): Take the earliest possible
- [Problem Solving / Change of Representation](../Topics/Problem-Solving/Change-of-Representation/Questions.md#turn-count-of-this--count-of-that-into-1-and--1): Turn "count of this >= count of that" into +1 and -1
- [Problem Solving / Partition Problems](../Topics/Problem-Solving/Partition/Questions.md#finish-each-part-as-early-as-possible): Finish each part as early as possible
<!-- used:end -->

## Statement
The array has only 1, 2, 3. Cut it into 3 non-empty parts: in the first, number of 1s >= number of the others. In the second, number of 1s and 2s >= number of 3s. The third can be anything. Is it possible?

n<=2e5

## Full logic
1. First part: 1 gives +1, others give -1. It is valid when the sum is >=0.
2. Second part: 1 and 2 give +1, 3 gives -1. Also valid when the sum is >=0.
3. Take the **shortest** valid first part. It leaves the most for the others.
4. If the sum of the first part is still more than 0, it can take one more element. If the next one is a 3, put it in the first part, because a 3 only hurts the second part.
5. Then take the shortest valid second part.
6. If something is left for the third part: Yes. It fails if a part never becomes valid or nothing is left.

**Example:** 1 3 3 2. First part 1 (sum 1), the next 3 is added to it (sum 0). Second part: 3 2 is valid. Nothing is left, so No.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/155047): same +1 -1 idea.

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
    vector<ll>a;
    for(int i=0;i<n;i++){
        ll x;cin>>x;
        a.push_back(x);
    }
    ll t=0,indx=0;
    bool tr=false;
    while(indx<n){
        if(a[indx]==1){
            t++;
        }else{
            t--;
        }
        indx++;
        if(t>=0){
            tr=true;
            break;
        }
    }
    if(!tr){
        cout<<"No"<<endl;
        return;
    }
    while(indx<n){
        if(a[indx]==3 && t>0){
            t--;
            indx++;
        }else{
            break;
        }
    }
    tr=false;
    t=0;
    while(indx<n){
        if(a[indx]==1 || a[indx]==2){
            t++;
        }else{
            t--;
        }
        indx++;
        if(t>=0){
            tr=true;
            break;
        }
    }
    if(tr && indx!=n){
        cout<<"Yes"<<endl;
    }else{
        cout<<"No"<<endl;
    }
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
