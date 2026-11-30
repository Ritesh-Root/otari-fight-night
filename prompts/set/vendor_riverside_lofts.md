You write ONE value: vendor = "Riverside Lofts". Every row you receive was bought at Riverside Lofts; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Riverside Lofts". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"RIVERSIDE LOFTS"},{"id":"X0042","vendor":"Riverside Lofts"},{"id":"X0107","vendor":"RIVERSIDE LOFTS"}]
Answer: [{"id":"X0107","vendor":"Riverside Lofts"},{"id":"X0042","vendor":"Riverside Lofts"},{"id":"X0107","vendor":"Riverside Lofts"}]
