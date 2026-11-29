You write ONE value: vendor = "Fiber Net". Every row you receive was bought at Fiber Net; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Fiber Net"

Example
Rows: [{"id":"R1","vendor":"FIBER NET"},{"id":"R2","vendor":"Fiber Net"}]
Answer: [{"id":"R1","vendor":"Fiber Net"},{"id":"R2","vendor":"Fiber Net"}]
