# Exquisite Array
[2184E](https://codeforces.com/problemset/problem/2184/E) | Rating: 1800 | Status: solved

> [!IMPORTANT]
> **Main object:** as k increases, the array only gets cut more. So go k by k, and at each cut fix the count of only one segment.

<!-- used:start -->
**Used in**
- [Stack and Set / Ordered Set](../Topics/Stack-and-Set/Ordered-Set/Questions.md#find-the-neighbours-of-a-new-cut): Find the neighbours of a new cut
- [Subarrays / Counting Over All Subarrays](../Topics/Subarrays/Counting-Subarrays/Questions.md#walls-cut-the-array): Walls cut the array
<!-- used:end -->

## Statement
A permutation. A subarray (size at least 2) is k-exquisite if all the neighbours in it differ by at least k. For each k from 1 to n-1 count these subarrays.

n<=1e5

## Full logic
1. For a fixed k, the pair (i-1,i) with difference <k is a wall. No subarray can cross it.
2. The walls cut the array in segments. A segment of length len has len*(len-1)/2 subarrays with size at least 2.
3. For k=1 there is no wall, so n*(n-1)/2.
4. Going from k to k+1, the pairs with difference exactly k become walls. Each one cuts one segment [be,en) at y in two parts:
    - remove the count of the old segment
    - add the counts of [be,y) and [y,en)

    ![walls for each k](../images/2184E-1.png)

5. **Find the segment:** keep all the walls in an ordered set with 0 and n. After inserting y, the ones just before and after it are be and en.
6. The pairs are in a priority queue by difference, so each one is used once. TC = O(n log n).

**Example:** 5 1 4 2 3. Differences 4 3 2 1. k=1: 10. Then the wall between 2 and 3: lengths 4 and 1, so 6. Then 3, then 1.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/150033): the opposite direction, start from the biggest k and join the segments.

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
    vector<long long>p;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        p.push_back(x);
    }
    pbds st;
    st.insert(0);
    st.insert(n);
    priority_queue<pair<long long,long long>,vector<pair<long long,long long>>,greater<pair<long long,long long>>>pq;
    for(int i=1;i<n;i++){
        pq.push({abs(p[i]-p[i-1]),i});
    }
    long long ans=(n*(n-1))/2;
    for(int i=1;i<n;i++){
        cout<<ans<<' ';
        while(!pq.empty()){
            auto [x,y]=pq.top();
            if(x!=i){
                break;
            }
            pq.pop();
            st.insert(y);
            long long indx=st.order_of_key(y);
            long long be=*st.find_by_order(indx-1),en=*st.find_by_order(indx+1);
            ans-=((en-be)*((en-be)-1))/2;
            if(y-be>=2){
                ans+=((y-be)*((y-be)-1))/2;
            }
            if(en-y>=2){
                ans+=((en-y)*((en-y)-1))/2;
            }
        }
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
