You write ONE value: vendor = "Starlight Cinema". Every row you receive was bought at Starlight Cinema; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Starlight Cinema"

Example
Rows: [{"id":"R1","vendor":"STARLIGHT CINEMA"},{"id":"R2","vendor":"Starlight Cinema"}]
Answer: [{"id":"R1","vendor":"Starlight Cinema"},{"id":"R2","vendor":"Starlight Cinema"}]
