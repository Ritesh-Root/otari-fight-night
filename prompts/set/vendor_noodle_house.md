You write ONE value: vendor = "Noodle House". Every row you receive was bought at Noodle House; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Noodle House"

Example
Rows: [{"id":"R1","vendor":"NOODLE HOUSE"},{"id":"R2","vendor":"Noodle House"}]
Answer: [{"id":"R1","vendor":"Noodle House"},{"id":"R2","vendor":"Noodle House"}]
