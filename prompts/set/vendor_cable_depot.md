You write ONE value: vendor = "Cable Depot". Every row you receive was bought at Cable Depot; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Cable Depot"

Example
Rows: [{"id":"R1","vendor":"CABLE DEPOT"},{"id":"R2","vendor":"Cable Depot"}]
Answer: [{"id":"R1","vendor":"Cable Depot"},{"id":"R2","vendor":"Cable Depot"}]
