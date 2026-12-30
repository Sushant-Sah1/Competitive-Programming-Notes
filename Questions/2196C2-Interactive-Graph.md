# Interactive Graph (Hard)
[2196C2](https://codeforces.com/problemset/problem/2196/C2) | Rating: 2000 | Status: solved after contest

> [!IMPORTANT]
> **Main object:** once we know everything below a vertex, all its paths give nothing new. We know how many there are, so **skip all of them at once**.

<!-- used:start -->
**Used in**
- [Graphs / Paths and Interactive Graphs](../Topics/Graphs/Paths/Questions.md#skip-what-is-already-known): Skip what is already known
- [Problem Solving / Problem Solving Techniques](../Topics/Problem-Solving/Techniques/Questions.md#dont-repeat-what-is-known): Don't repeat what is known
<!-- used:end -->

## Statement
Interactive. A hidden graph with directions and no cycles. Ask for the k-th path in the sorted list of all the paths. Find all the edges with at most n+m questions.

n<=30

## Full logic
1. In the sorted list, first come all the paths which start with 1, then with 2, and so on. After a path x, the paths which continue x come directly.
2. If a new path ends with ... u v, then u→v is an edge. This is how each edge is found.
3. **count[v]** = number of paths which start at v (v alone is also one).
4. When we get a path which ends at v and v is seen before, the next count[v] paths are only this path continued with everything below v. All of that is known. So jump: indx+=count[v].
5. If v is new, count[v]=1, so the jump is 1, the next path in the list.
6. After a path ending at v, all the earlier vertices of the path get count[v] more paths: count[x[i]]+=count[v].
7. Stop when the answer is 0 (no such path).

**Number of questions:** each edge is asked once, and each vertex alone is asked once. The first path is always "1", so start at index 2. That is saved for the last empty answer. Total n+m.

![page](../images/2196C2-1.png)

**Example:** edges 1→2, 1→3, 2→3. List: 1, 1 2, 1 2 3, 1 3, 2, 2 3, 3. Ask 2, 3, 4, 5. At "2" (index 5) count[2]=2, so jump to 7: "3". Then 8: empty. That is 6 questions = n+m.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/151052): same.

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
    vector<ll>count(n+1,1);
    long long indx=2;
    vector<vector<ll>>ans;
    while(true){
        cout<<'?'<<' '<<indx<<endl;
        ll l;cin>>l;
        vector<ll>x;
        for(int i=0;i<l;i++){
            ll y;cin>>y;
            x.push_back(y);
        }
        if(l==0){
            break;
        }else{
            ll y=count[x.back()];
            for(int i=0;i<l-1;i++){
                count[x[i]]+=y;
            }
            if(l>1){
                ans.push_back({x[l-2],x[l-1]});
            }
            indx+=y;
        }
    }
    cout<<"! "<<ans.size()<<endl;
    for(auto i:ans){
        cout<<i[0]<<' '<<i[1]<<endl;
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
