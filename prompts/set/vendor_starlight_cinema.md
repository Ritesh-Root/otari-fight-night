You write ONE value: vendor = "Starlight Cinema". Every row you receive was bought at Starlight Cinema; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Starlight Cinema". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"STARLIGHT CINEMA"},{"id":"X0042","vendor":"Starlight Cinema"},{"id":"X0107","vendor":"STARLIGHT CINEMA"}]
Answer: [{"id":"X0107","vendor":"Starlight Cinema"},{"id":"X0042","vendor":"Starlight Cinema"},{"id":"X0107","vendor":"Starlight Cinema"}]
