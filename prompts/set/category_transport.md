You write ONE value: category = "transport". Every row you receive is from a transport vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The category is always "transport". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Transport"},{"id":"X0042","category":""},{"id":"X0107","category":"Transport"}]
Answer: [{"id":"X0107","category":"transport"},{"id":"X0042","category":"transport"},{"id":"X0107","category":"transport"}]
