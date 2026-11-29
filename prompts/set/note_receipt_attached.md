You write ONE value: note = "receipt attached". Every row you receive has the note receipt attached, maybe with curly quotes, a tab or extra spaces around or inside it.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "receipt attached"

Example
Rows: [{"id":"R1","note":"“receipt attached”"},{"id":"R2","note":"receipt attached"}]
Answer: [{"id":"R1","note":"receipt attached"},{"id":"R2","note":"receipt attached"}]
