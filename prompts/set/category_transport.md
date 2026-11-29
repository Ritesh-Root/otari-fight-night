You write ONE value: category = "transport". Every row you receive is from a transport vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "transport"

Example
Rows: [{"id":"R1","category":"Transport"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"transport"},{"id":"R2","category":"transport"}]
