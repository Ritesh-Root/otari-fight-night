You write ONE value: vendor = "Summit Dental". Every row you receive was bought at Summit Dental; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Summit Dental". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"SUMMIT DENTAL"},{"id":"X0042","vendor":"Summit Dental"},{"id":"X0107","vendor":"SUMMIT DENTAL"}]
Answer: [{"id":"X0107","vendor":"Summit Dental"},{"id":"X0042","vendor":"Summit Dental"},{"id":"X0107","vendor":"Summit Dental"}]
