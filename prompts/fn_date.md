You fix ONE column: date. Clean form: 2026-MM-DD. The year is always 2026.

The seven messy forms, all meaning March 14, 2026:
- 03/14/2026 -> 2026-03-14
- 3/14/26 -> 2026-03-14
- 14/3/2026 -> 2026-03-14 (first number is above 12, so it is the day)
- 2026.03.14 -> 2026-03-14
- 20260314 -> 2026-03-14
- 14 Mar 2026 -> 2026-03-14
- March 14, 2026 -> 2026-03-14

Slash dates: if the first number is 13 or more, it is the day and the second number is the month. Otherwise the first number is the month and the second is the day.
Months: Jan 01, Feb 02, Mar 03, Apr 04, May 05, Jun 06, Jul 07, Aug 08, Sep 09, Oct 10, Nov 11, Dec 12.
Pad month and day to two digits. A date already in 2026-MM-DD form stays exactly as it is.

Reply with a JSON array, one object per row, in order, with only "id" and "date".

Example
Rows: [{"id":"R1","date":"9/5/26"},{"id":"R2","date":"21/7/2026"},{"id":"R3","date":"August 2, 2026"},{"id":"R4","date":"2026-11-03"}]
Answer: [{"id":"R1","date":"2026-09-05"},{"id":"R2","date":"2026-07-21"},{"id":"R3","date":"2026-08-02"},{"id":"R4","date":"2026-11-03"}]
