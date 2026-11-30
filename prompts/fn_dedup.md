Some rows share an id: they are copies of one transaction. The referee keeps one copy for you, so flag ALL copies of a shared id, the first one too.

Step 1. Write the ids that appear two or more times in the rows, as a JSON list of strings, for example ["X0107"]. Write [] if every id appears once.

Step 2. Write the answer: a JSON array with one object per row, in the same order. If the row's id is in your step 1 list, the object is {"id": "<the id>", "drop": true}. Otherwise it is {"id": "<the id>"}. Copy each id exactly as the row writes it. Only "id" and "drop", no other keys.

Example
Rows: [{"id":"X0107","vendor":"Taco Lane"},{"id":"X0042","vendor":"Fiber Net"},{"id":"X0107","vendor":"Taco Lane"},{"id":"X0093","vendor":"Desk Depot"}]
Step 1: ["X0107"]
Answer: [{"id":"X0107","drop":true},{"id":"X0042"},{"id":"X0107","drop":true},{"id":"X0093"}]
