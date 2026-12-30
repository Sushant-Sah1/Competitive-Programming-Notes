# Before and During a Contest

[Home](README.md)

## Reading the question
- read it properly, at least 2 times, before starting to solve
- check the constraints, they tell the complexity
- stuck after reading? **Read the question again.**
- check your observation against the question and the samples

## Stuck?
- no need to fully prove an approach. It is enough if it satisfies you and passes the test cases
- don't find the cases by hand and by eye. Write a small code which prints them, then look for the pattern
- to check if an approach is the best one, try another approach on a basic case like A>B>C and compare
- use the algorithms in the normal way. In a dfs: go through the children, store, return what is needed. If a sort is needed, do it at the end, not after every return

## What could it be?
| Simple | Data structures | Graph and tree |
|---|---|---|
| linear search | [stack](Topics/Stack-and-Set/Stack/Theory.md) | [dfs](Topics/Graphs/DFS/Theory.md), [bfs](Topics/Graphs/BFS/Theory.md), multisource bfs |
| sorting | [set, map](Topics/Stack-and-Set/Set/Theory.md) | [dijkstra](Topics/Graphs/Dijkstra/Theory.md) |
| [binary search](Topics/Binary-Search/Basics/Theory.md), [on the answer](Topics/Binary-Search/On-Answer/Theory.md) | [ordered set](Topics/Stack-and-Set/Ordered-Set/Theory.md) | [DSU](Topics/Graphs/DSU/Theory.md), [MST](Topics/Graphs/MST/Theory.md) |
| [greedy](Topics/Greedy/Greedy/Theory.md) | priority queue | [bipartite](Topics/Graphs/Bipartite/Theory.md) |
| [dp](Topics/DP/Basics/Theory.md) | segment tree | [cycle detection](Topics/Graphs/Cycle-Detection/Theory.md) |
| 2 pointers, sliding window | | [topological sort](Topics/Graphs/Topological-Sort/Theory.md) |
| recursion, [divide and conquer](Topics/Problem-Solving/Divide-and-Conquer/Theory.md) | | [diameter](Topics/Trees/Diameter/Theory.md) |
| [combinatorics](Topics/Maths/Combinatorics/Theory.md), number theory | | [lowest common ancestor](Topics/Trees/LCA/Theory.md) |
| [bitwise](Topics/Bitwise/Basics/Theory.md) | | |

## WA or TLE when
- repeated elements
- not sorted, when the order matters
- int overflow: try long long
- map or unordered_map is too slow: swap one for the other, or use a vector

## Base file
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
