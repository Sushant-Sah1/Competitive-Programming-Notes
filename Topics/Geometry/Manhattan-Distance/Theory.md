# Manhattan Distance

[Questions for this](Questions.md) | [Home](../../../README.md)

## What is it
Distance between (x1,y1) and (x2,y2) when we can move only along x and y:

**|x1-x2| + |y1-y2|**

The x part and the y part don't affect each other. So **solve it in 1D first (only x), then do the same for y**.

**Use case:** (1,2) and (5,5): 4+3 = 7.

## Pairing points for the biggest total
n points (n is even), make n/2 pairs such that the sum of their distances is the biggest.

### 1D: a partition in the middle
Put a partition with an **equal number of points on both sides**: `. . | . .`

Take any point from the left and pair it with any point from the right. The way between them always crosses the partition, so:

distance = (left point to partition) + (partition to right point)

Add it for all the pairs: each point gives its own distance to the partition, once. **So the total is the same, no matter who is paired with whom.**

![each distance is cut by the partition](../../../images/manhattan-1d.png)

**Use case:** 1 2 | 5 9

| pairs | total |
|---|---|
| 1-5, 2-9 | 4+7 = 11 |
| 1-9, 2-5 | 8+3 = 11 |
| 1-2, 5-9 (same side) | 1+4 = 5 |

**Why it is the biggest:** the distance of a pair can never be more than going through the partition. Two points on the same side don't need to cross it, so they give less (or equal, if one is on the partition).

### 2D: two partitions
One partition for x and one for y, each with half of the points on both sides. They make 4 quarters. If each pair is from **opposite quarters**, it crosses both partitions. So x and y are both the biggest at the same time.

![pairs from opposite quarters](../../../images/2122C-1.png)

## Which side is a point on?
Use its **rank** (index after sorting), not its value.
```cpp
vector<pair<ll,ll>>xcoor;          // {x,index of the point}
sort(xcoor.begin(),xcoor.end());
vector<ll>sortedxpos(n);
for(int i=0;i<n;i++){
    sortedxpos[xcoor[i].second]=i;
}
// sortedxpos[i]<n/2 means point i is on the left side
```
**Use case:** x = 1 1 1 5. By rank it is 1 1 | 1 5, 2 on each side. By value (like the average, 2) it is 1 1 1 | 5, and the sides are not equal.

## What to look for
- a sum of distances or differences, and we choose the pairs
- it is in 2D, but x and y can be solved separately

## Ideas and their questions
<!-- ideas:start -->
- [Equal points on both sides of a partition](Questions.md#equal-points-on-both-sides-of-a-partition): Manhattan Pairs
<!-- ideas:end -->
