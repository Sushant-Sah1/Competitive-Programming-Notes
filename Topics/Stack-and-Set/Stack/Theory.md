# Stack

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
The last one added is the first one removed. `st.push(x)`, `st.top()`, `st.pop()`, `st.empty()`.

Used when we need to look at the previous elements and the coming ones together, and when a new element can make the old ones useless.

## Nearest greater element
For each element, find the closest bigger one on its right.

**Thinking:** go from right to left. If a new element is bigger than the ones in the stack, those are useless for everybody on the left, because the new one is closer and bigger. So pop them.

![next greater of each bar](../../../images/next-greater.png)

```cpp
stack<ll>st;
vector<ll>ans(n,-1);
for(int i=n-1;i>=0;i--){
    while(!st.empty()){
        if(st.top()<=a[i]){
            st.pop();
        }else{
            break;
        }
    }
    if(!st.empty()){
        ans[i]=st.top();
    }
    st.push(a[i]);
}
```
**Use case:** 5 3 6 7 2 1 4

| element | stack before (top first) | popped | answer |
|---|---|---|---|
| 4 | empty | | -1 |
| 1 | 4 | | 4 |
| 2 | 1 4 | 1 | 4 |
| 7 | 2 4 | 2 4 | -1 |
| 6 | 7 | | 7 |
| 3 | 6 7 | | 6 |
| 5 | 3 6 7 | 3 | 6 |

Every element is pushed once and popped at most once, so O(n) even with the loop inside.

- greater on the left: go from left to right
- smaller: change the sign of the comparison
- need the distance or the index: push indices and not values

## The stack is sorted
After the popping, the values in the stack are sorted. So we can also **binary search** inside it (use a vector as the stack).

## Brackets
Push `(`. On `)` pop if the top is `(`, else push it. What is left at the end is unmatched, and it always looks like `)))(((`.

**Without a stack:** if only the count matters, keep t=0, do t++ on `(` and t-- on `)`. It is not regular when
- going from the left, a `)` comes when t<=0 (no `(` before it)
- or some `(` has no `)` after it. Going from the right and counting `)`, a `(` comes when there is none left. In one pass it means t>0 at the end

**Use case:** `())(`. t = 1, 0, then `)` comes at t=0. Not regular.

## Ideas and their questions
<!-- ideas:start -->
- [Remove what can never be useful again](Questions.md#remove-what-can-never-be-useful-again): Simons and Beating Peaks, Yet Another Real Number Problem
- [Nearest smaller on both sides](Questions.md#nearest-smaller-on-both-sides): Largest Rectangle in Histogram
- [Binary search in the stack](Questions.md#binary-search-in-the-stack): Prefix Maximum Invariance
- [Matching brackets](Questions.md#matching-brackets): Cost of a Bracket Sequence
<!-- ideas:end -->
