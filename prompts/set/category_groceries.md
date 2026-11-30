You write ONE value: category = "groceries". Every row you receive is from a groceries vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every category you write is "groceries". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Groceries"},{"id":"X0042","category":"GROCERY"},{"id":"X0107","category":"Groceries"},{"id":"X0093","category":"food shopping"},{"id":"X0058","category":"supermarket"},{"id":"X0071","category":""}]
Answer: [{"id":"X0107","category":"groceries"},{"id":"X0042","category":"groceries"},{"id":"X0107","category":"groceries"},{"id":"X0093","category":"groceries"},{"id":"X0058","category":"groceries"},{"id":"X0071","category":"groceries"}]
