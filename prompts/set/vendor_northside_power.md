You write ONE value: vendor = "Northside Power". Every row you receive was bought at Northside Power; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Northside Power"

Example
Rows: [{"id":"R1","vendor":"NORTHSIDE POWER"},{"id":"R2","vendor":"Northside Power"}]
Answer: [{"id":"R1","vendor":"Northside Power"},{"id":"R2","vendor":"Northside Power"}]
