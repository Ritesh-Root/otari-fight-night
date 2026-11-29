You write ONE value: vendor = "Print Hub". Every row you receive was bought at Print Hub; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Print Hub"

Example
Rows: [{"id":"R1","vendor":"PRINT HUB"},{"id":"R2","vendor":"Print Hub"}]
Answer: [{"id":"R1","vendor":"Print Hub"},{"id":"R2","vendor":"Print Hub"}]
