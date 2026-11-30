You write ONE value: category = "entertainment". Every row you receive is from a entertainment vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every category you write is "entertainment". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Entertainment"},{"id":"X0042","category":"fun"},{"id":"X0107","category":"Entertainment"},{"id":"X0093","category":"leisure"},{"id":"X0058","category":"Movies & Music"},{"id":"X0071","category":""}]
Answer: [{"id":"X0107","category":"entertainment"},{"id":"X0042","category":"entertainment"},{"id":"X0107","category":"entertainment"},{"id":"X0093","category":"entertainment"},{"id":"X0058","category":"entertainment"},{"id":"X0071","category":"entertainment"}]
