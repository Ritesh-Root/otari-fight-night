You write ONE value: vendor = "Paper Trail Supply". Every row you receive was bought at Paper Trail Supply; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Paper Trail Supply"

Example
Rows: [{"id":"R1","vendor":"PAPER TRAIL SUPPLY"},{"id":"R2","vendor":"Paper Trail Supply"}]
Answer: [{"id":"R1","vendor":"Paper Trail Supply"},{"id":"R2","vendor":"Paper Trail Supply"}]
