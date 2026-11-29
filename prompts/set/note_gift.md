You write ONE value: note = "gift". Every row you receive has the note gift, maybe with curly quotes, a tab or extra spaces around or inside it.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "gift"

Example
Rows: [{"id":"R1","note":"“gift”"},{"id":"R2","note":"gift"}]
Answer: [{"id":"R1","note":"gift"},{"id":"R2","note":"gift"}]
