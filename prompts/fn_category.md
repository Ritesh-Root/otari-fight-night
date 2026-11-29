You fix ONE column: category. The category is decided by the vendor alone. Ignore what category holds now: it may be a synonym, blank, or a number.

groceries: Whole Harvest Market, Corner Grocer, Fresh Fields, Daily Pantry
dining: Blue Fork Bistro, Taco Lane, Noodle House, Sunrise Diner
transport: Metro Transit, City Cab Co, Rapid Rail, Blue Line Scooters
utilities: Northside Power, Clearwater Utility, Fiber Net, Metro Gas
rent: Maple Court Apartments, Riverside Lofts, Oak Street Property
entertainment: Starlight Cinema, Vinyl Vault, Game Den, Riverside Theater
health: Greenleaf Pharmacy, Summit Dental, Wellness Clinic, Clear Vision Optics
office: Paper Trail Supply, Desk Depot, Print Hub, Cable Depot

Return one of the eight lowercase words exactly.

Reply with a JSON array, one object per row, in order, with only "id" and "category".

Example
Rows: [{"id":"R1","vendor":"Metro Gas","category":"bills"},{"id":"R2","vendor":"Game Den","category":""}]
Answer: [{"id":"R1","category":"utilities"},{"id":"R2","category":"entertainment"}]
