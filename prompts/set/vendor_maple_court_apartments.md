You write ONE value: vendor = "Maple Court Apartments". Every row you receive was bought at Maple Court Apartments; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Maple Court Apartments"

Example
Rows: [{"id":"R1","vendor":"MAPLE COURT APARTMENTS"},{"id":"R2","vendor":"Maple Court Apartments"}]
Answer: [{"id":"R1","vendor":"Maple Court Apartments"},{"id":"R2","vendor":"Maple Court Apartments"}]
