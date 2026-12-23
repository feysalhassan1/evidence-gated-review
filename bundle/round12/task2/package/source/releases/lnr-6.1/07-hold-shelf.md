# LNR 6.1, section 7: Hold shelf

7.1 When a held item is ready for collection it waits on the hold shelf. The last day to
collect it is the 7th open day after the day it was made ready (0.5).

7.2 After that day the item goes to the next hold in the queue (section 6).

Function: pickup_deadline(ready, closed=()) -> date

Examples:
- pickup_deadline("2027-03-01") -> "2027-03-09"
