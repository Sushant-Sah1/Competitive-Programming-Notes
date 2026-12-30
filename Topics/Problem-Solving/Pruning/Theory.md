# Pruning Cases

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Big constraints or many cases, but only a few of them can give the answer. Find those few, then brute force.

Pruning also means stopping a loop or a recursion, when it is sure that going further **can't give a better answer**.

## How to find the few cases
1. **One part has a limit.** In `i*j-k*(a|b)` the second part is at most 2*n*k. So a pair whose i*j is lower than the best by more than that can never win.
2. **No easy answer means a very special input.** If every easy case fails, the numbers have to double each time. Then there are only 30 of them.
3. **The answer is near the ends.** Then try from the ends, and stop.
4. **The answer has only two possible values.** Prove that it is dmin or dmin-1, then only check the first one.
5. **Loop over the values and not the items.** For a divisor x there are only C/x different results.

6. **It grows too fast to be long.** If each value is at least the sum of the two before it, it grows like Fibonacci. The 79th one is already about 1e16.

## The harmonic sum
N/1+N/2+N/3+...+N/N is about N*log N. So "for each x, go over all the multiples of x" is fast, even if it looks like N^2.

**Use case:** N=2e5. The sum is about 2.4e6, and N^2 is 4e10.

## Break or skip
- if all the next ones are also worse, use `break`
- if only this one is bad, use `continue`

Without the break it can still be TLE, even with the right condition.

## Ideas and their questions
<!-- ideas:start -->
- [One part of the expression has a limit](Questions.md#one-part-of-the-expression-has-a-limit): Cobb
- [No easy answer means very few elements](Questions.md#no-easy-answer-means-very-few-elements): Even Modulo Pair
- [Stop when it can't get better](Questions.md#stop-when-it-cant-get-better): Problem about GCD
- [Only two possible answers](Questions.md#only-two-possible-answers): Maple and Tree Beauty (Easy and Hard)
- [Loop over results, not items](Questions.md#loop-over-results-not-items): Price Tags
<!-- ideas:end -->
