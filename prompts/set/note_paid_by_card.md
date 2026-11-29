You write ONE value: note = "paid by card". Every row you receive has the note paid by card, maybe with curly quotes, a tab or extra spaces around or inside it.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "paid by card"

Example
Rows: [{"id":"R1","note":"“paid by card”"},{"id":"R2","note":"paid by card"}]
Answer: [{"id":"R1","note":"paid by card"},{"id":"R2","note":"paid by card"}]
