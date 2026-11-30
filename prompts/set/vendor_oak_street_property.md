You write ONE value: vendor = "Oak Street Property". Every row you receive was bought at Oak Street Property; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Oak Street Property". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"OAK STREET PROPERTY"},{"id":"X0042","vendor":"Oak Street Property"},{"id":"X0107","vendor":"OAK STREET PROPERTY"}]
Answer: [{"id":"X0107","vendor":"Oak Street Property"},{"id":"X0042","vendor":"Oak Street Property"},{"id":"X0107","vendor":"Oak Street Property"}]
