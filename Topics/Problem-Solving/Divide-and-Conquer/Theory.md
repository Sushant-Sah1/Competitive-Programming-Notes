# Divide and Conquer

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Break the problem into smaller parts of the **same kind**, solve each part by recursion, and make the answer from them.
1. **Divide:** split the elements into parts
2. **Conquer:** solve each part with the same function
3. **Combine:** make the full answer from the answers of the parts (min, max, sum, merge...)

The recursion stops when a part is so small that its answer is known.

It comes rarely in contests, so it is easy to miss. When the elements split into groups which don't need each other, think of it.

## Why it works: check the TC and SC
Recursion looks slow, as each call makes 2 more calls. But don't count the calls, **count the elements in one level**.

After dividing, each element goes into only one part. So one level goes over each element only once, and it doesn't matter how uneven the parts are.

![each level has the same total](../../../images/dnc-levels.png)

**TC = (work of one level) * (number of levels) = n * levels**

| How it is split | Levels | TC | For n=2e5 |
|---|---|---|---|
| 2 halves, go over all elements | log n = 18 | n*log n | 3.6e6, fine |
| 2 groups by a yes/no check, with only L checks | L | n*L | fine if L is small |
| only 1 element is removed each time | n | n*n | 4e10, too slow |
| each element goes in **both** parts | levels = L | n*2^L | too slow |

**SC:** the left part is finished before the right part starts, and its memory is free by then. So only one path of the tree is in memory at a time. That is at most n for each level, so n*levels is always enough. Merge sort needs only O(n).

**So divide and conquer is allowed when:**
- each element goes into only one part
- the levels are few, like log n
- dividing and combining is about O(size of the part)
- the parts don't need each other

If the same part comes again and again, it is [dp](../../DP/Basics/Theory.md) and not this.

## Template
Every divide and conquer has this shape.
```
solve(part):
    if the part is very small: return its answer
    divide it into left and right
    x=solve(left)
    y=solve(right)
    return combine(x,y)
```

## Basic use case: merge sort
Sort the left half, sort the right half, then join the 2 sorted halves. TC = O(n log n), SC = O(n)
```cpp
void merge(vector<ll>&a,ll l,ll m,ll r){
    vector<ll>t;
    ll i=l,j=m+1;
    while(i<=m && j<=r){
        if(a[i]<=a[j]){
            t.push_back(a[i]);i++;
        }else{
            t.push_back(a[j]);j++;
        }
    }
    while(i<=m){
        t.push_back(a[i]);i++;
    }
    while(j<=r){
        t.push_back(a[j]);j++;
    }
    for(int x=0;x<(ll)t.size();x++){
        a[l+x]=t[x];
    }
}

void mergesort(vector<ll>&a,ll l,ll r){
    if(l>=r){
        return;                  // 1 element, already sorted
    }
    ll m=(l+r)/2;
    mergesort(a,l,m);            // left half
    mergesort(a,m+1,r);          // right half
    merge(a,l,m,r);              // join the 2 sorted halves
}
// mergesort(a,0,n-1);
```
**Example:** 5 2 4 1

| step | array |
|---|---|
| divide | 5 2 / 4 1 |
| divide | 5 / 2 / 4 / 1 |
| join | 2 5 / 1 4 |
| join | 1 2 4 5 |

## Keep in mind
- write the base case first
- each part must be smaller than before, or have one step less left. Otherwise the recursion never ends
- pass the vector by reference. Otherwise each call copies it
- before coding, check TC = (work of one level) * (number of levels)

## What to look for
- the answer is in the left part, in the right part, or crosses the middle
- after one decision the elements split into groups, and the same question is asked again in each group
- the groups don't need each other
- the answers of the parts can be joined quickly

## Ideas and their questions
<!-- ideas:start -->
- [Split by the highest bit, then ask the same question again](Questions.md#split-by-the-highest-bit-then-ask-the-same-question-again): Learning Bitwise Operations
<!-- ideas:end -->
