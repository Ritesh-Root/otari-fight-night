You write ONE value: vendor = "Taco Lane". Every row you receive was bought at Taco Lane; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Taco Lane". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"TACO LANE"},{"id":"X0042","vendor":"Taco Lane"},{"id":"X0107","vendor":"TACO LANE"}]
Answer: [{"id":"X0107","vendor":"Taco Lane"},{"id":"X0042","vendor":"Taco Lane"},{"id":"X0107","vendor":"Taco Lane"}]
