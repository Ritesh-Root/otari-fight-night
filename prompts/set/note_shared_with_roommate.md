You write ONE value: note = "shared with roommate". Every row you receive has the note shared with roommate, maybe with curly quotes, a tab or extra spaces around or inside it.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "shared with roommate"

Example
Rows: [{"id":"R1","note":"“shared with roommate”"},{"id":"R2","note":"shared with roommate"}]
Answer: [{"id":"R1","note":"shared with roommate"},{"id":"R2","note":"shared with roommate"}]
