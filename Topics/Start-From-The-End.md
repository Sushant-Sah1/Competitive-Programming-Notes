# Start From The End

Too many cases when you ask "which inputs can reach the goal"? Ask the other way: **take the finished state and see what the operation can do to it.**

- Works well when an operation can be undone (a swap, a flip).
- The finished state has a simple shape, so one operation gives only a few shapes.
- Then check whether the input is one of those shapes.

## Questions
<!-- questions:start -->
| Question | Rating | How it is used there |
|---|---|---|
| [Goods on the Shelf](../Problems/2233D-Goods-on-the-Shelf.md) | 1900 | ask what one swap does to a finished shelf, not which shelves can be fixed |
<!-- questions:end -->
