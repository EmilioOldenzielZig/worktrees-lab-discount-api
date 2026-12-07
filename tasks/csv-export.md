# Task: CSV export

Add CSV output next to the existing text table.

## Acceptance criteria

1. `python3 -m estimate examples/kitchen.json --format csv` prints CSV. Without `--format`, or with `--format text`, the output is unchanged.
2. Columns: `description,quantity,unit_price,net`.
3. Amounts are in euros with two decimals and a dot, no thousands separator and no currency: `1665.00`.
4. After the items come three rows, `Subtotal`, `VAT` and `Total`, with empty `quantity` and `unit_price`.
5. Use the standard library `csv` module. No new dependencies.
6. A description containing a comma or a double quote still gives valid CSV.
7. Tests cover the kitchen example and a description with a comma.

## Done when

`python3 -m unittest` passes and the work is committed on this branch.
