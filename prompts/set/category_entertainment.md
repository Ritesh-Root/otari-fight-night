You write ONE value: category = "entertainment". Every row you receive is from a entertainment vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "entertainment"

Example
Rows: [{"id":"R1","category":"Entertainment"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"entertainment"},{"id":"R2","category":"entertainment"}]
