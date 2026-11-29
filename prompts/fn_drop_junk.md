Every row you receive is junk: its id is empty. It is a repeated header line, a TOTAL line, a row of dashes, or a blank row.

For every row return exactly {"id": "", "drop": true}. Same number of objects, same order. No other fields, no prose.

Example
Rows: [{"id":"","date":"---","vendor":"---","amount":"---","category":"---","note":"---"},{"id":"","date":"","vendor":"","amount":"","category":"","note":""}]
Answer: [{"id":"","drop":true},{"id":"","drop":true}]
