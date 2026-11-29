You fix ONE column: amount. Clean form: a plain number with exactly two decimals, like 1234.50 or 7.05. No currency sign, no "USD", no comma, no space.

Messy forms and their clean form:
- "$1,234.50" -> "1234.50"
- "1,234.50" -> "1234.50"
- "USD 42.00" -> "42.00"
- "42.00 USD" -> "42.00"
- "$ 42.00" -> "42.00"
- "1234.5" -> "1234.50"
- "1234.500" -> "1234.50"
- "18.40" stays "18.40"

Swapped row: sometimes amount holds a word (a category such as groceries, bills, Rent, fun) or is empty, and category holds the money value. Then read the number from category.

Never round, never change a digit, never invent a number.

Reply with a JSON array, one object per row, in order, with only "id" and "amount".

Example
Rows: [{"id":"R1","amount":"$1,020.00","category":"rent"},{"id":"R2","amount":"leisure","category":"USD 64.30"}]
Answer: [{"id":"R1","amount":"1020.00"},{"id":"R2","amount":"64.30"}]
