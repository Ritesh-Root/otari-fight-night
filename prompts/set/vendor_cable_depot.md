You write ONE value: vendor = "Cable Depot". Every row you receive was bought at Cable Depot; only the way the vendor is written differs (capital letters, extra spaces).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The vendor is always "Cable Depot". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"CABLE DEPOT"},{"id":"X0042","vendor":"Cable Depot"},{"id":"X0107","vendor":"CABLE DEPOT"}]
Answer: [{"id":"X0107","vendor":"Cable Depot"},{"id":"X0042","vendor":"Cable Depot"},{"id":"X0107","vendor":"Cable Depot"}]
