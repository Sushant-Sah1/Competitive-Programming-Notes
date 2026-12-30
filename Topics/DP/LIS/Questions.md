# Longest Increasing Subsequence: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Best one ending at i](#best-one-ending-at-i): Longest Increasing Subsequence (length and printing), Number of Longest Increasing Subsequence
- [The same LIS with another condition](#the-same-lis-with-another-condition): Largest Divisible Subset, Longest String Chain, Parabola Independence
- [The ones that stay form the LIS](#the-ones-that-stay-form-the-lis): Mukhammadali and the Smooth Array
- [From both sides](#from-both-sides): Longest Bitonic Subsequence, Parabola Independence
- [No decreasing subsequence of length 3](#no-decreasing-subsequence-of-length-3): Inversion Graph Coloring (Easy)
<!-- ideas:end -->

## Best one ending at i
**Idea:** the last element decides what can come next. So keep the best answer ending at each element.

### Longest Increasing Subsequence (length and printing)
- the base question, directly the template
- for printing, store the index it came from

[Open the question](../../../Questions/Longest-Increasing-Subsequence.md)

### Number of Longest Increasing Subsequence
- keep the count with the length. Better length: count restarts. Equal length: add.

[Open the question](../../../Questions/Number-of-LIS.md)

## The same LIS with another condition
**Idea:** sort first if the order doesn't matter, then change "smaller" to the condition of the question. It works when the condition passes on (a before b, b before c gives a before c).

### Largest Divisible Subset
- condition is nums[i]%nums[j]==0. Divisibility passes on, so checking only the neighbour is enough.

[Open the question](../../../Questions/Largest-Divisible-Subset.md)

### Longest String Chain
- sort by length, and the condition is "one letter more". Checked with two pointers.

[Open the question](../../../Questions/Longest-String-Chain.md)

### Parabola Independence
- never meeting means one is above the other, and "above" passes on
- sort by sign of a and height of the vertex, then the independent ones form a chain

[Open the question](../../../Questions/2195F-Parabola-Independence.md)

## The ones that stay form the LIS
**Idea:** for "least cost to make it sorted", don't think of what to change. Think of what stays. It has to be in order already, so maximise it.

### Mukhammadali and the Smooth Array
- the ones that stay are a non-decreasing subsequence, and we maximise their cost in place of the length

[Open the question](../../../Questions/2167G-Smooth-Array.md)

## From both sides
**Idea:** LIS ending at i from the left + the same from the right - 1 gives the best one through i.

### Longest Bitonic Subsequence
- i is the peak, both sides go down from it

[Open the question](../../../Questions/Longest-Bitonic-Subsequence.md)

### Parabola Independence
- the answer is needed for every parabola, so chain below + chain above - 1

[Open the question](../../../Questions/2195F-Parabola-Independence.md)

## No decreasing subsequence of length 3
**Idea:** keep the biggest element, and the biggest one which has a bigger one before it. If a new element is smaller than the second value, there are 3 decreasing.

### Inversion Graph Coloring (Easy)
- 2 colours means no 3 decreasing
- both values are the dp state: dp[i][biggest][second]

[Open the question](../../../Questions/2143D1-Inversion-Graph-Coloring.md)
