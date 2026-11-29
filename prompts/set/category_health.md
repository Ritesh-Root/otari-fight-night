You write ONE value: category = "health". Every row you receive is from a health vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "health"

Example
Rows: [{"id":"R1","category":"Health"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"health"},{"id":"R2","category":"health"}]
