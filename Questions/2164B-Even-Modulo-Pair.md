# Even Modulo Pair
[2164B](https://codeforces.com/problemset/problem/2164/B) | Rating: 1000 | Status: solved

> [!IMPORTANT]
> **Main object:** if there is no easy answer, every number is at least double the previous one. So there are only about 30 numbers, and brute force works.

<!-- used:start -->
**Used in**
- [Problem Solving / Pruning Cases](../Topics/Problem-Solving/Pruning/Questions.md#no-easy-answer-means-very-few-elements): No easy answer means very few elements
<!-- used:end -->

## Statement
A strictly increasing array. Find x<y from it with y%x even, or print -1.

n<=1e5, a[i]<=1e9

## How to identify
n is big, but try to see when the answer does **not** exist. The arrays without an answer must be very special.

## Full logic
1. **Two even numbers:** even % even is always even. Done.
2. **Two odd numbers next to each other with y<=2*x:** y%x = y-x, odd - odd = even. Done.
3. If none of them is there: at most 1 even number, and each odd number is more than double the previous odd one. 1, 3, 7, 15... So at most about 30 odd numbers till 1e9.
4. With at most ~31 numbers check all the pairs.

**Example:** 2 3 13 37. One even. 13>2*3 and 37>2*13. All pairs: 3%2=1, 13%2=1, 37%2=1, 13%3=1, 37%3=1, 37%13=11. So -1.

## What went wrong
WA from returning as soon as an answer was found, while the input was still being read. The next test then starts from the wrong place. Read everything first.

## Editorial
[Tutorial](https://codeforces.com/blog/entry/148126): same.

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
    vector<long long>b;
    for(int i=0;i<n;i++){
        long long x;cin>>x;
        b.push_back(x);
    }
    vector<long long>a;
    for(auto i:b){
        if(a.empty()){
            a.push_back(i);
        }else{
            if(a.back()<i){
                a.push_back(i);
            }
        }
    }
    n=a.size();
    long long e1=-1,e2=-1;
    for(int i=0;i<n;i++){
        if(a[i]%2==0){
            if(e1==-1){
                e1=a[i];
            }else{
                e2=a[i];
                cout<<e1<<' '<<e2<<endl;
                return;
            }
        }
    }
    for(int i=0;i<n-1;i++){
        if(a[i]%2==1 && a[i+1]%2==1 && 2*a[i]>=a[i+1]){
            cout<<a[i]<<' '<<a[i+1]<<endl;
            return;
        }
    }
    for(int i=0;i<n;i++){
        for(int j=i+1;j<n;j++){
            if((a[j]%a[i])%2==0 && a[j]!=a[i]){
                cout<<a[i]<<' '<<a[j]<<endl;
                return;
            }
        }
    }
    cout<<-1<<endl;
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
