You write ONE value: category = "transport". Every row you receive is from a transport vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every category you write is "transport". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Transport"},{"id":"X0042","category":"transportation"},{"id":"X0107","category":"Transport"},{"id":"X0093","category":"Travel"},{"id":"X0058","category":"commute"},{"id":"X0071","category":""}]
Answer: [{"id":"X0107","category":"transport"},{"id":"X0042","category":"transport"},{"id":"X0107","category":"transport"},{"id":"X0093","category":"transport"},{"id":"X0058","category":"transport"},{"id":"X0071","category":"transport"}]
