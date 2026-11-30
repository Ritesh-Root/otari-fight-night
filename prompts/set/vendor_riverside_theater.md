You write ONE value: vendor = "Riverside Theater". Every row you receive was bought at Riverside Theater; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Riverside Theater". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"RIVERSIDE THEATER"},{"id":"X0042","vendor":"Riverside Theater"},{"id":"X0107","vendor":"RIVERSIDE THEATER"}]
Answer: [{"id":"X0107","vendor":"Riverside Theater"},{"id":"X0042","vendor":"Riverside Theater"},{"id":"X0107","vendor":"Riverside Theater"}]
