You write ONE value: vendor = "Oak Street Property". Every row you receive was bought at Oak Street Property; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Oak Street Property"

Example
Rows: [{"id":"R1","vendor":"OAK STREET PROPERTY"},{"id":"R2","vendor":"Oak Street Property"}]
Answer: [{"id":"R1","vendor":"Oak Street Property"},{"id":"R2","vendor":"Oak Street Property"}]
