# Task: percentage discount

Add an optional percentage discount to the estimate.

## Acceptance criteria

1. The discount is a whole percentage from 0 to 100, applied to the subtotal before VAT.
2. The discount amount is rounded to whole cents, half up.
3. VAT is calculated on the discounted subtotal and rounded once.
4. A discount below 0 or above 100 raises `ValueError`.
5. The text output shows a `Discount` line only when the discount is above 0.
6. `python3 -m estimate examples/kitchen.json --discount 10` prints a total of `1,783.22 EUR`.
7. Tests cover 0 %, 10 % on the kitchen example, 100 %, and invalid values.

## Done when

`python3 -m unittest` passes and the work is committed on this branch.
