You write ONE value: vendor = "City Cab Co". Every row you receive was bought at City Cab Co; only the way the vendor is written differs (capital letters, extra spaces, a tab).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every vendor you write is "City Cab Co". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"\tCITY CAB CO"},{"id":"X0042","vendor":"cITY  cAB  cO"},{"id":"X0107","vendor":"\tCITY CAB CO"},{"id":"X0093","vendor":"City Cab Co   "}]
Answer: [{"id":"X0107","vendor":"City Cab Co"},{"id":"X0042","vendor":"City Cab Co"},{"id":"X0107","vendor":"City Cab Co"},{"id":"X0093","vendor":"City Cab Co"}]
