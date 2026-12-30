# Counting Over All Subarrays

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
An array has n*(n+1)/2 subarrays. For "count the good subarrays" or "sum over all subarrays" we can't go through all of them. There are 4 ways.

## 1. Fix one end and count the other
For each i, how many subarrays which end at i are good? Add them for all i.
- **from the previous one:** those which end at i-1 are extended by a[i], plus the new one [i]
- **remove the bad ones:** all that end at i, minus the ones which are not good

**Use case:** subarrays where every element is <3, in 1 2 5 1. Ending at each place: 1, 2, 0, 1. Total 4.

## 2. Contribution
Don't go subarray by subarray. **Fix an element or a pair, and count the subarrays which contain it.**

Element i (0 indexed): (i+1) choices for l and (n-i) for r, so `(i+1)*(n-i)`.

![choices on the left and on the right](../../../images/contribution.png)

A pair i<j: `(i+1)*(n-j)`.

If the element is valid only in some subarrays, the main thing is to find **till where on the left and on the right it is valid** (left and right pointer). Then multiply the choices of both sides.

Way 1 is mostly for the **number** of subarrays, way 2 is mostly for a **total value** over all of them.

**Use case:** sum of all the subarrays of 1 2 3: 1*(1*3)+2*(2*2)+3*(3*1) = 3+8+9 = 20.

## 3. Complementary
Count the opposite and subtract it from the total. Good when "at least one" is asked.

## 4. Divide and conquer
[Theory](../../Problem-Solving/Divide-and-Conquer/Theory.md). Cut in the middle, solve both halves, and add the ones which cross the middle.

## Segments with walls
If some neighbouring pairs can't be together, they are walls. A segment of length len has `len*(len+1)/2` subarrays, or `len*(len-1)/2` with size at least 2.

![a wall cuts the array](../../../images/walls.png)

## Ideas and their questions
<!-- ideas:start -->
- [Count for each element how many subarrays it is in](Questions.md#count-for-each-element-how-many-subarrays-it-is-in): Total Matching Pairs, Prefix Maximum Invariance
- [Fix one end](Questions.md#fix-one-end): Good Schedule
- [Walls cut the array](Questions.md#walls-cut-the-array): Exquisite Array
- [Number of blocks in a range](Questions.md#number-of-blocks-in-a-range): Masha and the Garland
<!-- ideas:end -->
