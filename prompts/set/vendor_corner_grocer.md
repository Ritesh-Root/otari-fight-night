You write ONE value: vendor = "Corner Grocer". Every row you receive was bought at Corner Grocer; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Corner Grocer"

Example
Rows: [{"id":"R1","vendor":"CORNER GROCER"},{"id":"R2","vendor":"Corner Grocer"}]
Answer: [{"id":"R1","vendor":"Corner Grocer"},{"id":"R2","vendor":"Corner Grocer"}]
