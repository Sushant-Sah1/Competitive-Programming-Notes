# Binary Search Basics

[Home](../../../README.md)

## What is it
Used when there is a **trend**: as the parameter increases, the thing we look at only increases or only decreases.

![trend](../../../images/binary-search.jpg)

Then check the middle. One half can be thrown away. 1e9 values need only 30 checks.

## Find a value in a sorted array
```cpp
ll search(vector<ll>&a,ll y){      // index of y, or -1
    ll l=0,r=(ll)a.size()-1;
    while(l<=r){
        ll m=(l+r)/2;
        if(a[m]==y){
            return m;
        }else if(a[m]>y){
            r=m-1;                 // y can only be on the left
        }else{
            l=m+1;                 // y can only be on the right
        }
    }
    return -1;
}
```
**Use case:** a = 2 3 4 9 21 31 50, y=21

| l | r | m | a[m] | next |
|---|---|---|---|---|
| 0 | 6 | 3 | 9 | smaller, l=4 |
| 4 | 6 | 5 | 31 | bigger, r=4 |
| 4 | 4 | 4 | 21 | found at 4 |

**First place where y comes:** when a[m]==y, store `ans=m` and go on with `r=m-1`. For the last place go on with `l=m+1`.

## lower_bound and upper_bound
They do this for us in O(log n), on a sorted vector.
- `lower_bound` = first element >=x
- `upper_bound` = first element >x

![lower and upper bound of 3](../../../images/bounds.png)

```cpp
ll x=lower_bound(a.begin(),a.end(),3)-a.begin();   // 1
ll y=upper_bound(a.begin(),a.end(),3)-a.begin();   // 4
cout<<y-x<<endl;                                   // 3, how many 3s
```
- elements smaller than x: `lower_bound` index
- elements bigger than x: n - `upper_bound` index
- if there is no such element, it gives the end (index n)

For a set use its own function, see [Set and Map](../../Stack-and-Set/Set/Theory.md).

## Keep in mind
- the array must be sorted
- use `l=m+1` and `r=m-1`. With l++ and r-- only 1 element is removed each time, so it is O(n) and not O(log n)

Next: [binary search on the answer](../On-Answer/Theory.md), where we search the answer itself and not an array.
