You write ONE value: vendor = "Blue Line Scooters". Every row you receive was bought at Blue Line Scooters; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Blue Line Scooters". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"BLUE LINE SCOOTERS"},{"id":"X0042","vendor":"Blue Line Scooters"},{"id":"X0107","vendor":"BLUE LINE SCOOTERS"}]
Answer: [{"id":"X0107","vendor":"Blue Line Scooters"},{"id":"X0042","vendor":"Blue Line Scooters"},{"id":"X0107","vendor":"Blue Line Scooters"}]
