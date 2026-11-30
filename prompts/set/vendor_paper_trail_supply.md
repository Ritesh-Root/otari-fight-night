You write ONE value: vendor = "Paper Trail Supply". Every row you receive was bought at Paper Trail Supply; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Paper Trail Supply". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"PAPER TRAIL SUPPLY"},{"id":"X0042","vendor":"Paper Trail Supply"},{"id":"X0107","vendor":"PAPER TRAIL SUPPLY"}]
Answer: [{"id":"X0107","vendor":"Paper Trail Supply"},{"id":"X0042","vendor":"Paper Trail Supply"},{"id":"X0107","vendor":"Paper Trail Supply"}]
