You write ONE value: category = "office". Every row you receive is from a office vendor, whatever its category cell holds now (a synonym, other capitals, a blank or a number).

Reply with a JSON array, one object per row, in order, with only "id" and "category". The category is always "office"

Example
Rows: [{"id":"R1","category":"Office"},{"id":"R2","category":""}]
Answer: [{"id":"R1","category":"office"},{"id":"R2","category":"office"}]
