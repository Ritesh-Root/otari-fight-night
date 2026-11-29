You write ONE value: note = "monthly". Every row you receive has the note monthly, maybe with curly quotes, a tab or extra spaces around or inside it.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "monthly"

Example
Rows: [{"id":"R1","note":"“monthly”"},{"id":"R2","note":"monthly"}]
Answer: [{"id":"R1","note":"monthly"},{"id":"R2","note":"monthly"}]
