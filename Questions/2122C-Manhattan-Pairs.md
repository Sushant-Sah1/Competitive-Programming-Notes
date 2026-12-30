# Manhattan Pairs
[2122C](https://codeforces.com/problemset/problem/2122/C) | Rating: 1700 | Status: solved

> [!IMPORTANT]
> **Main object:** solve it in 1D first. With a partition that has equal points on both sides, any left point with any right point gives the biggest total. In 2D use one partition for x and one for y.

<!-- used:start -->
**Used in**
- [Geometry / Manhattan Distance](../Topics/Geometry/Manhattan-Distance/Questions.md#equal-points-on-both-sides-of-a-partition): Equal points on both sides of a partition
- [Greedy / Greedy](../Topics/Greedy/Greedy/Questions.md#small-half-with-big-half): Small half with big half
<!-- used:end -->

## Statement
n points, n is even. Make n/2 pairs with the biggest total Manhattan distance.

n<=2e5

## Full logic
1. **1D version (only x):** put a partition with n/2 points on each side, `. . | . .`. Pair any point from the left with any point from the right.
    - distance = (left point to partition) + (partition to right point)
    - so in the total each point gives its own distance to the partition, and it doesn't matter who is paired with whom
    - no other pairing can give more, as a pair can never be farther than going through the partition

    ![each distance is cut by the partition](../images/manhattan-1d.png)

2. **2D:** the same is true for y. So we want each pair to cross both partitions, the one of x and the one of y.
3. Sort by x and mark the first n/2 as small. Sort by y and do the same. Each point is in one of 4 groups:
    - q1: x small, y small
    - q2: x big, y small
    - q3: x small, y big
    - q4: x big, y big
4. Pair q1 with q4 and q2 with q3. Then each pair crosses both partitions.

    ![opposite quarters](../images/2122C-1.png)

5. The sizes match: q1+q3=n/2 (x small) and q3+q4=n/2 (y big), so q1=q4. In the same way q2=q3.
6. Divide by the **number of points**, not by value. By value the two sides can have different sizes. By rank (index after sorting) also handles equal values.

**Example (the picture):** (1,2) (2,6) (3,1) (5,5) (6,3) (7,7)

| pair | distance |
|---|---|
| (1,2) with (5,5) | 4+3 = 7 |
| (3,1) with (7,7) | 4+6 = 10 |
| (2,6) with (6,3) | 4+3 = 7 |

Total = 24, the biggest possible.

## What went wrong
Took the farthest pair each time. It fails even the samples: taking the best pair now can leave bad pairs for the others.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/144876): same.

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
    vector<pair<long long,long long>>xcoor;
    vector<pair<long long,long long>>ycoor;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        long long y;cin>>y;
        xcoor.push_back({x,i});
        ycoor.push_back({y,i});
    }
    sort(xcoor.begin(),xcoor.end());
    sort(ycoor.begin(),ycoor.end());
    vector<long long>sortedxpos(n);
    vector<long long>sortedypos(n);
    for(int i=0;i<n;i++){
        sortedxpos[xcoor[i].second]=i;
        sortedypos[ycoor[i].second]=i;
    }
    vector<long long>q1;
    vector<long long>q2;
    vector<long long>q3;
    vector<long long>q4;
    for(int i=0;i<n;i++){
        if(sortedxpos[i]<(n/2) && sortedypos[i]<(n/2)){
            q1.push_back(i);
        }else if(sortedxpos[i]>=(n/2) && sortedypos[i]<(n/2)){
            q2.push_back(i);
        }else if(sortedxpos[i]<(n/2) && sortedypos[i]>=(n/2)){
            q3.push_back(i);
        }else{
            q4.push_back(i);
        }
    }
    for(int i=0;i<q1.size();i++){
        cout<<q1[i]+1<<' '<<q4[i]+1<<endl;
    }
    for(int i=0;i<q2.size();i++){
        cout<<q2[i]+1<<' '<<q3[i]+1<<endl;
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
