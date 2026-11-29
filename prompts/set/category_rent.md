You write ONE value: category = "rent". Every row you receive is from a rent vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "rent"

Example
Rows: [{"id":"R1","category":"Rent"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"rent"},{"id":"R2","category":"rent"}]
