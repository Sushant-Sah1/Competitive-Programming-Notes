# Counting Ways: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Ways with it + ways without it](#ways-with-it--ways-without-it): Count Subsets With Sum K, Even String
- [Sum and difference fix one part](#sum-and-difference-fix-one-part): Count Partitions With Given Difference, Target Sum
- [Boil many cases down to a few remainders](#boil-many-cases-down-to-a-few-remainders): Abhinav's Lost Array
- [Each chosen item can be used in many ways](#each-chosen-item-can-be-used-in-many-ways): Marble Council
<!-- ideas:end -->

## Ways with it + ways without it
**Idea:** dp[j] = ways to make j. A new item x adds the ways of j-x to it.

### Count Subsets With Sum K
- the base question, directly the template

[Open the question](../../../Questions/Count-Subsets-With-Sum-K.md)

### Even String
- each letter goes fully on the odd places or fully on the even places, so choose the letters whose counts add up to sum/2
- number of choices = dp[sum/2]
- arrangements are the same for every choice, so just multiply once
- skip the letters with count 0, otherwise the ways double

[Open the question](../../../Questions/2086D-Even-String.md)

## Sum and difference fix one part
**Idea:** from `s1-s2=diff` and `s1+s2=sum` we get `s1=(diff+sum)/2`. So counting partitions becomes counting subsets with a fixed sum.

### Count Partitions With Given Difference
- count subsets with sum (diff+sum)/2, and it is 0 if diff+sum is odd

[Open the question](../../../Questions/Count-Partitions-With-Given-Difference.md)

### Target Sum
- + numbers are s1, - numbers are s2, so s1-s2=target
- or keep a map of all the values which can be made with their ways

[Open the question](../../../Questions/Target-Sum.md)

## Boil many cases down to a few remainders
**Idea:** when values are huge but only the remainder of the sum matters, group the values by remainder. dp has only m states, and each group multiplies the ways by its size.

### Abhinav's Lost Array
- values are till 1e9, but only the sum mod 3 matters
- cnt[t] = how many values in [l,r] have remainder t
- go place by place: `cur[j]+=dp[(j-t+3)%3]*cnt[t]`

[Open the question](../../../Questions/696453G-Abhinavs-Lost-Array.md)

## Each chosen item can be used in many ways
**Idea:** if choosing an item itself has w ways, multiply when taking it: `dp[j]+=w*dp[j-size]`.

### Marble Council
- item = one value, size = its count, and it can be in the answer 1 to count times, so ways = count
- only totals >= the biggest count are allowed, so add dp[j] from there

[Open the question](../../../Questions/2165B-Marble-Council.md)
