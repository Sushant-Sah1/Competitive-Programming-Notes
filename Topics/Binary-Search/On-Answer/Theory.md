# Binary Search

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Used when there is a **trend**: as the parameter increases, the thing we look at only increases or only decreases.

![trend](../../../images/binary-search.jpg)

Then check the middle. One half can be thrown away. 1e9 values need only 30 checks.

## In a sorted array
`lower_bound` = first element >=x, `upper_bound` = first element >x. Both O(log n).

For a set use its own function: `st.lower_bound(x)`. Writing `lower_bound(st.begin(),st.end(),x)` on a set is O(n), as a set can't jump to the middle.

## Binary search on the answer
Don't search in an array, search the answer itself.
1. Take a possible answer m.
2. Write a check: can we do it with m?
3. If m works then every smaller (or bigger) one works too. That is the trend.
```cpp
ll l=0,r=1e9,ans=-1;   // ans must be right even if no m works
while(l<=r){
    ll m=(l+r)/2;
    if(check(m)){
        ans=m;
        l=m+1;    // m works, try better. For minimum it is r=m-1
    }else{
        r=m-1;    // for minimum it is l=m+1
    }
}
```

**Use case:** stalls at 1 2 4 8 9 and 3 cows. Put them so that the least distance is as big as possible. l=0, r=8.

| m | can 3 cows be placed with distance >=m? | next |
|---|---|---|
| 4 | 1, 8, then nothing. No | r=3 |
| 1 | 1, 2, 4. Yes | l=2 |
| 2 | 1, 4, 8. Yes | l=3 |
| 3 | 1, 4, 8. Yes | l=4, stop |

Answer 3.

## What to look for
- "maximise the minimum" or "minimise the maximum"
- a limit is given (at most k) and one value decides everything
- it is easy to check an answer, but hard to find it
- we want something small and big at the same time. Fix one, make the other the best

## Keep in mind
- **if every check fails, what is in ans?** Initialise it for that case.
- keep the range as small as possible, a big range makes the sums inside check overflow
- inside check, stop as soon as the limit is crossed
- values equal to m (ties) may need to be counted separately

## Ideas and their questions
<!-- ideas:start -->
- [Search the value of the last one taken](Questions.md#search-the-value-of-the-last-one-taken): Bomb
- [Maximise the minimum with a limited cost](Questions.md#maximise-the-minimum-with-a-limited-cost): Precision Alignment
- [Fix the limit, then do the best under it](Questions.md#fix-the-limit-then-do-the-best-under-it): Fewer Batteries, Gas Station
- [Search the answer, check it from the biggest part](Questions.md#search-the-answer-check-it-from-the-biggest-part): Test Generator
<!-- ideas:end -->
