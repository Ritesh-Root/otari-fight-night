Some rows share an id: they are copies of one transaction. Keep only the LAST copy of each id.

Go through the rows in order. If a row's id appears again further down the list, this row is an earlier copy: answer it with "drop": true. Otherwise (its id appears only once, or this is its last copy) answer it without "drop".

Reply with a JSON array, one object per row, in the same order, with only "id" and, for an earlier copy, "drop": true. Copy each id exactly as the row writes it.

Example
Rows: [{"id":"X0107","vendor":"Taco Lane"},{"id":"X0042","vendor":"Fiber Net"},{"id":"X0107","vendor":"Taco Lane"},{"id":"X0093","vendor":"Desk Depot"}]
Answer: [{"id":"X0107","drop":true},{"id":"X0042"},{"id":"X0107"},{"id":"X0093"}]
