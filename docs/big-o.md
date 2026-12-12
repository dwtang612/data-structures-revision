# Big-O in plain English

Big-O answers one question: **as the input grows, how does the work grow?**

It ignores constants and small details. An algorithm that does `3n + 5` steps
and one that does `n` steps are both O(n), because both double when n doubles.

## The ones you'll see

| Big-O | Name | Example | 1,000 items | 1,000,000 items |
|---|---|---|---|---|
| O(1) | constant | `my_list[5]`, dict lookup | 1 step | 1 step |
| O(log n) | logarithmic | binary search | ~10 steps | ~20 steps |
| O(n) | linear | scanning a list once | 1,000 | 1,000,000 |
| O(n log n) | "n log n" | merge sort, `sorted()` | ~10,000 | ~20,000,000 |
| O(n²) | quadratic | checking every pair | 1,000,000 | 1,000,000,000,000 |

The jump from O(n) to O(n²) is why interview problems keep asking "can you do
better than checking every pair?"

## How to figure it out

- **One loop over the input:** O(n).
- **A loop inside a loop, both over the input:** O(n²).
- **Halving the problem each step** (binary search, walking down a balanced tree): O(log n).
- **Splitting in half AND doing O(n) work at each level** (merge sort): O(n log n).
- **Watch for hidden loops.** `x in my_list`, `my_list.pop(0)`, `my_list.insert(0, x)`
  and slicing `my_list[a:b]` are all O(n) themselves. Put one inside a loop
  and you've quietly written O(n²).

## Amortized O(1)

Your DynamicArray's `append` is usually one step, but when the block is full
it copies everything: O(n) for that one call.

Doubling makes this rare. Copies happen at sizes 4, 8, 16, 32, and so on.
Adding n items costs about n steps for the appends plus 4 + 8 + 16 + ... + n
for the copies, which adds up to less than 2n. So n appends cost under 3n steps
total: **O(1) per append on average.** That average-over-a-sequence idea is
called amortized cost.

If you grew by a fixed +4 each time instead of doubling, you'd copy at every
fourth append and the total becomes O(n²). Doubling is the whole trick.

## Space complexity

Same idea, applied to memory. "O(1) extra memory" means you use a few
variables no matter how big the input is. "O(n) extra memory" means you build
something that grows with the input, like a set of everything you've seen.

Many problems are a trade: use O(n) memory (a dict) to cut time from O(n²) to O(n).
`two_sum` is the classic example.
