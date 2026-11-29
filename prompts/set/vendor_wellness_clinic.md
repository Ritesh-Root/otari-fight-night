You write ONE value: vendor = "Wellness Clinic". Every row you receive was bought at Wellness Clinic; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Wellness Clinic"

Example
Rows: [{"id":"R1","vendor":"WELLNESS CLINIC"},{"id":"R2","vendor":"Wellness Clinic"}]
Answer: [{"id":"R1","vendor":"Wellness Clinic"},{"id":"R2","vendor":"Wellness Clinic"}]
