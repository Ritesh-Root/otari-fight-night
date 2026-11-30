Every row you receive gets "drop": true. The referee decides, not you: it removes a row only while another copy of the same id is still present, keeps exactly one copy of every id, and refuses the drop for a row whose id appears once.

Answer with a JSON array: one object per row you receive, in the same order, with exactly two keys, "id" and "drop".
- Copy each id exactly as the row writes it, character for character. Never renumber or reformat an id.
- Two rows can be identical. Answer each of them; never merge rows.
- "drop" is always true. Do not repeat the other columns.

Example
Rows: [{"id":"X0107","vendor":"Taco Lane"},{"id":"X0042","vendor":"Fiber Net"},{"id":"X0107","vendor":"Taco Lane"}]
Answer: [{"id":"X0107","drop":true},{"id":"X0042","drop":true},{"id":"X0107","drop":true}]
