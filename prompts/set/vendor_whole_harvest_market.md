You write ONE value: vendor = "Whole Harvest Market". Every row you receive was bought at Whole Harvest Market; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Whole Harvest Market"

Example
Rows: [{"id":"R1","vendor":"WHOLE HARVEST MARKET"},{"id":"R2","vendor":"Whole Harvest Market"}]
Answer: [{"id":"R1","vendor":"Whole Harvest Market"},{"id":"R2","vendor":"Whole Harvest Market"}]
