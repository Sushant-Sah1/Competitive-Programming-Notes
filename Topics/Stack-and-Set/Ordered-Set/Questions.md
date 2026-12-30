# Ordered Set: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Find the neighbours of a new cut](#find-the-neighbours-of-a-new-cut): Exquisite Array
- [Count the bigger ones before](#count-the-bigger-ones-before): Problem from Yuzhnouralsk
<!-- ideas:end -->

## Find the neighbours of a new cut
**Idea:** keep all the cut places in the set. After adding a new one, the ones just before and after it are the ends of the segment which was cut.

### Exquisite Array
- index = order_of_key(y), and the neighbours are find_by_order(index-1) and (index+1)

[Open the question](../../../Questions/2184E-Exquisite-Array.md)

## Count the bigger ones before
**Idea:** insert from left to right, and for each one ask how many in the set are bigger.

### Problem from Yuzhnouralsk
- inversions of the prefix sums, with less_equal as they can repeat

[Open the question](../../../Questions/2289D-Yuzhnouralsk.md)
