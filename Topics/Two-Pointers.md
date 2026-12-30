# Two Pointers

Works when moving one pointer forward means the other never has to go back.

- Two sorted lists: "for each x in A, how many in B are bigger?" Sort both, one pass.
- Window: grow the right side, shrink the left while the window is bad. Needs: if a window is good, every smaller window inside it is good.

Code: [Templates/Arrays](../Templates/Arrays.md)

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Zhily and Barknights](../Problems/2224D-Zhily-and-Barknights.md) | 1600 | two sorted lists of fractions, one pointer that only moves forward |
<!-- questions:end -->
