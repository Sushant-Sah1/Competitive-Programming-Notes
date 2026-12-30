# Pruning Cases: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [One part of the expression has a limit](#one-part-of-the-expression-has-a-limit): Cobb
- [No easy answer means very few elements](#no-easy-answer-means-very-few-elements): Even Modulo Pair
- [Stop when it can't get better](#stop-when-it-cant-get-better): Problem about GCD
- [Only two possible answers](#only-two-possible-answers): Maple and Tree Beauty (Easy and Hard)
- [Loop over results, not items](#loop-over-results-not-items): Price Tags
<!-- ideas:end -->

## One part of the expression has a limit
**Idea:** if the second part can change the answer by at most L, then only the ones whose first part is within L of the best are worth checking.

### Cobb
- the OR part is at most 2*n*k, so skip the pairs whose i*j is already too small

[Open the question](../../../Questions/1554B-Cobb.md)

## No easy answer means very few elements
**Idea:** remove the easy cases first. What is left must grow very fast, so it is small enough for brute force.

### Even Modulo Pair
- no two evens, and the odd ones more than double each time: at most ~31 numbers

[Open the question](../../../Questions/2164B-Even-Modulo-Pair.md)

## Stop when it can't get better
**Idea:** go in the order from the best possible, and break when the rest can't beat the current answer.

### Problem about GCD
- p only increases, so if q is already below the best q the distance can't be better

[Open the question](../../../Questions/2043D-Problem-about-GCD.md)

## Only two possible answers
**Idea:** prove that the answer is one of two values, then a single check decides.

### Maple and Tree Beauty (Easy and Hard)
- the answer can only be dmin or dmin-1

[Open the question](../../../Questions/2138C-Maple-and-Tree-Beauty.md)

## Loop over results, not items
**Idea:** group the items by their result. The number of different results is small, and the total over all choices is a harmonic sum.

### Price Tags
- for each x there are only C/x new prices, each one from a prefix count

[Open the question](../../../Questions/2144D-Price-Tags.md)
