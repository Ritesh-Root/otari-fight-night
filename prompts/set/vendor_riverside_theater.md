You write ONE value: vendor = "Riverside Theater". Every row you receive was bought at Riverside Theater; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Riverside Theater"

Example
Rows: [{"id":"R1","vendor":"RIVERSIDE THEATER"},{"id":"R2","vendor":"Riverside Theater"}]
Answer: [{"id":"R1","vendor":"Riverside Theater"},{"id":"R2","vendor":"Riverside Theater"}]
