You write ONE value: vendor = "Clear Vision Optics". Every row you receive was bought at Clear Vision Optics; only the way the vendor is written differs (capital letters, extra spaces).

Reply with a JSON array, one object per row, in order, with only "id" and "vendor". The vendor is always "Clear Vision Optics"

Example
Rows: [{"id":"R1","vendor":"CLEAR VISION OPTICS"},{"id":"R2","vendor":"Clear Vision Optics"}]
Answer: [{"id":"R1","vendor":"Clear Vision Optics"},{"id":"R2","vendor":"Clear Vision Optics"}]
