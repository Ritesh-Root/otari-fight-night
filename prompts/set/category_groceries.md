You write ONE value: category = "groceries". Every row you receive is from a groceries vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "groceries"

Example
Rows: [{"id":"R1","category":"Groceries"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"groceries"},{"id":"R2","category":"groceries"}]
