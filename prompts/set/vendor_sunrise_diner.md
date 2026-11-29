You write ONE value: vendor = "Sunrise Diner". Every row you receive was bought at Sunrise Diner; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Sunrise Diner"

Example
Rows: [{"id":"R1","vendor":"SUNRISE DINER"},{"id":"R2","vendor":"Sunrise Diner"}]
Answer: [{"id":"R1","vendor":"Sunrise Diner"},{"id":"R2","vendor":"Sunrise Diner"}]
