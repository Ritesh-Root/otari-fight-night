You write ONE value: note = "". Every row you receive has an empty note, maybe holding only spaces or a tab.

Reply with a JSON array, one object per row, in order, with only "id" and "note". The note is always "" (empty)

Example
Rows: [{"id":"R1","note":"  "},{"id":"R2","note":""}]
Answer: [{"id":"R1","note":""},{"id":"R2","note":""}]
