You write ONE value: category = "entertainment". Every row you receive is from a entertainment vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The category is always "entertainment". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Entertainment"},{"id":"X0042","category":""},{"id":"X0107","category":"Entertainment"}]
Answer: [{"id":"X0107","category":"entertainment"},{"id":"X0042","category":"entertainment"},{"id":"X0107","category":"entertainment"}]
