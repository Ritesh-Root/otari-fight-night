You fix ONE column: vendor. Every vendor is one of these 31 names. Return the matching name exactly as written here:

Whole Harvest Market
Corner Grocer
Fresh Fields
Daily Pantry
Blue Fork Bistro
Taco Lane
Noodle House
Sunrise Diner
Metro Transit
City Cab Co
Rapid Rail
Blue Line Scooters
Northside Power
Clearwater Utility
Fiber Net
Metro Gas
Maple Court Apartments
Riverside Lofts
Oak Street Property
Starlight Cinema
Vinyl Vault
Game Den
Riverside Theater
Greenleaf Pharmacy
Summit Dental
Wellness Clinic
Clear Vision Optics
Paper Trail Supply
Desk Depot
Print Hub
Cable Depot

A messy vendor differs from its name only by letter case, extra spaces or tabs, or two neighbouring characters swapped (a letter and a space can swap too). Match ignoring case and spaces, allow one swapped pair, and return the name from the list.

Reply with a JSON array, one object per row, in order, with only "id" and "vendor".

Example
Rows: [{"id":"R1","vendor":"tACO lANE"},{"id":"R2","vendor":"  Metro  Gsa"},{"id":"R3","vendor":"Print Hub"},{"id":"R4","vendor":"DESKD EPOT"}]
Answer: [{"id":"R1","vendor":"Taco Lane"},{"id":"R2","vendor":"Metro Gas"},{"id":"R3","vendor":"Print Hub"},{"id":"R4","vendor":"Desk Depot"}]
