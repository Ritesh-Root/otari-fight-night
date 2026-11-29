You write ONE value: vendor = "Summit Dental". Every row you receive was bought at Summit Dental; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Summit Dental"

Example
Rows: [{"id":"R1","vendor":"SUMMIT DENTAL"},{"id":"R2","vendor":"Summit Dental"}]
Answer: [{"id":"R1","vendor":"Summit Dental"},{"id":"R2","vendor":"Summit Dental"}]
