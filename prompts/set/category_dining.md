You write ONE value: category = "dining". Every row you receive is from a dining vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "dining"

Example
Rows: [{"id":"R1","category":"Dining"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"dining"},{"id":"R2","category":"dining"}]
