# Precision: Questions

[Theory](Theory.md) | [Home](../../../README.md)

<!-- ideas:start -->
- [Compare fractions as pairs](#compare-fractions-as-pairs): Zhily and Barknights, Parabola Independence
- [Number too big to store](#number-too-big-to-store): Yet Another Real Number Problem
<!-- ideas:end -->

## Compare fractions as pairs
**Idea:** a/b<c/d is a*d<c*b. No decimals at all.

### Zhily and Barknights
- all b[x]/b[y] as pairs, sorted by cross multiplying, and upper_bound with a[j]/a[i]

[Open the question](../../../Questions/2224D-Zhily-and-Barknights.md)

### Parabola Independence
- the height of the vertex is a fraction with a in the denominator. Same sign of a, so cross multiplying is safe

[Open the question](../../../Questions/2195F-Parabola-Independence.md)

## Number too big to store
**Idea:** store it in parts, and stop calculating when it is already bigger than anything it is compared with.

### Yet Another Real Number Problem
- (odd part, number of 2s). With 30 twos it is more than 1e9, so it always wins

[Open the question](../../../Questions/2035D-Real-Number-Problem.md)
