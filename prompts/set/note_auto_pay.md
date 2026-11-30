You write ONE value: note = "auto-pay". Every row you receive has the note auto-pay, maybe with curly quotes, a tab or extra spaces around or inside it.

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "note".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- Every note you write is "auto-pay". What the cell holds now does not matter, even when it looks like a real value: never copy it.
- Do not repeat the other columns.

Example
Rows: [{"id":"X0107","note":"“auto-pay”"},{"id":"X0042","note":"\tauto-pay"},{"id":"X0107","note":"“auto-pay”"},{"id":"X0093","note":"auto-pay   "}]
Answer: [{"id":"X0107","note":"auto-pay"},{"id":"X0042","note":"auto-pay"},{"id":"X0107","note":"auto-pay"},{"id":"X0093","note":"auto-pay"}]
