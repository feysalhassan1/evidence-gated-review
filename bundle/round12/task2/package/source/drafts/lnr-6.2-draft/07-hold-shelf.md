# LNR 6.2 (draft), section 7: Hold shelf

DRAFT for consultation, release 6.2. Not approved. It has no standing until the register
shows it as approved and in force.

7.1 When a held item is ready for collection it waits on the hold shelf. The last day to
collect it is the 5th open day after the day it was made ready (0.5).

7.2 After that day the item goes to the next hold in the queue (section 6).

Function: pickup_deadline(ready, closed=()) -> date

Examples:
- pickup_deadline("2027-03-01") -> "2027-03-06"
