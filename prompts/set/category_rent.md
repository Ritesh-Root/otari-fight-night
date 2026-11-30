You write ONE value: category = "rent". Every row you receive is from a rent vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every category you write is "rent". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Rent"},{"id":"X0042","category":"housing"},{"id":"X0107","category":"Rent"},{"id":"X0093","category":"RENT"},{"id":"X0058","category":"apartment"},{"id":"X0071","category":""}]
Answer: [{"id":"X0107","category":"rent"},{"id":"X0042","category":"rent"},{"id":"X0107","category":"rent"},{"id":"X0093","category":"rent"},{"id":"X0058","category":"rent"},{"id":"X0071","category":"rent"}]
