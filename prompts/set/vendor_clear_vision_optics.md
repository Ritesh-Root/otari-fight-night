You write ONE value: vendor = "Clear Vision Optics". Every row you receive was bought at Clear Vision Optics; only the way the vendor is written differs (capital letters, extra spaces, a tab).

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "vendor".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every vendor you write is "Clear Vision Optics". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"\tCLEAR VISION OPTICS"},{"id":"X0042","vendor":"cLEAR  vISION  oPTICS"},{"id":"X0107","vendor":"\tCLEAR VISION OPTICS"},{"id":"X0093","vendor":"Clear Vision Optics   "}]
Answer: [{"id":"X0107","vendor":"Clear Vision Optics"},{"id":"X0042","vendor":"Clear Vision Optics"},{"id":"X0107","vendor":"Clear Vision Optics"},{"id":"X0093","vendor":"Clear Vision Optics"}]
