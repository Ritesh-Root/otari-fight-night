You write ONE value: note = "auto-pay". Every row you receive has the note auto-pay, maybe with curly quotes, a tab or extra spaces around or inside it.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "auto-pay"

Example
Rows: [{"id":"R1","note":"“auto-pay”"},{"id":"R2","note":"auto-pay"}]
Answer: [{"id":"R1","note":"auto-pay"},{"id":"R2","note":"auto-pay"}]
