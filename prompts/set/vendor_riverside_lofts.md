You write ONE value: vendor = "Riverside Lofts". Every row you receive was bought at Riverside Lofts; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Riverside Lofts"

Example
Rows: [{"id":"R1","vendor":"RIVERSIDE LOFTS"},{"id":"R2","vendor":"Riverside Lofts"}]
Answer: [{"id":"R1","vendor":"Riverside Lofts"},{"id":"R2","vendor":"Riverside Lofts"}]
