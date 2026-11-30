You write ONE value: vendor = "Clearwater Utility". Every row you receive was bought at Clearwater Utility; only the way the vendor is written differs (capital letters, extra spaces, a tab).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every vendor you write is "Clearwater Utility". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"\tCLEARWATER UTILITY"},{"id":"X0042","vendor":"cLEARWATER  uTILITY"},{"id":"X0107","vendor":"\tCLEARWATER UTILITY"},{"id":"X0093","vendor":"Clearwater Utility   "}]
Answer: [{"id":"X0107","vendor":"Clearwater Utility"},{"id":"X0042","vendor":"Clearwater Utility"},{"id":"X0107","vendor":"Clearwater Utility"},{"id":"X0093","vendor":"Clearwater Utility"}]
