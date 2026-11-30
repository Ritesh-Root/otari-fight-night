You write ONE value: note = "gift". Every row you receive has the note gift, maybe with curly quotes, a tab or extra spaces around or inside it.

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "note".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- The note is always "gift". Do not repeat the other columns.

Example
Rows: [{"id":"X0107","note":"“gift”"},{"id":"X0042","note":"gift"},{"id":"X0107","note":"“gift”"}]
Answer: [{"id":"X0107","note":"gift"},{"id":"X0042","note":"gift"},{"id":"X0107","note":"gift"}]
