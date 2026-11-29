Some rows share an id: they are copies of one transaction. The referee keeps one copy for you.

Count how often each id appears in the rows you get. Return one object per row, in order:
- if the id appears two or more times, return {"id": "<the id>", "drop": true} for EVERY copy, the first one included
- if the id appears once, return {"id": "<the id>"}

Only "id" and "drop". No other fields.

Example
Rows: [{"id":"R7","vendor":"Taco Lane"},{"id":"R2","vendor":"Fiber Net"},{"id":"R7","vendor":"Taco Lane"},{"id":"R9","vendor":"Desk Depot"}]
Answer: [{"id":"R7","drop":true},{"id":"R2"},{"id":"R7","drop":true},{"id":"R9"}]
