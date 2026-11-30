You write ONE value: category = "office". Every row you receive is from a office vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "category".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every category you write is "office". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","category":"Office"},{"id":"X0042","category":"office supplies"},{"id":"X0107","category":"Office"},{"id":"X0093","category":"work"},{"id":"X0058","category":"Supplies"},{"id":"X0071","category":""}]
Answer: [{"id":"X0107","category":"office"},{"id":"X0042","category":"office"},{"id":"X0107","category":"office"},{"id":"X0093","category":"office"},{"id":"X0058","category":"office"},{"id":"X0071","category":"office"}]
