## 7. SLA clock

7.1 Business days are Monday to Friday, except holidays.

7.2 Holidays are the dates in the "holidays" list of the corporate calendar
feed. This repository carries a snapshot of the feed at data/holidays.json.
load_holidays(path) reads such a file and returns the holidays as a set of
date objects.

7.3 Calendar basis. The raw due date is the publication date plus N calendar
days. If the raw due date is not a business day, the due date moves back one
day at a time until it reaches a business day or the publication date,
whichever comes first.

7.4 Business basis. The publication date itself never counts. Day 1 is the
first business day after the publication date; the due date is business
day N.

7.5 N = 0 gives the publication date on either basis. A negative N or an
unknown basis is invalid input (0.4).

Function: add_sla(published, days, basis, holidays) -> date
published is a date, days is N, basis is "calendar" or "business", holidays
is a collection of dates.

Examples (holidays as in the feed snapshot):
- add_sla(2026-12-22, 3, "calendar") -> 2026-12-24   (the 25th is a holiday)
- add_sla(2026-12-25, 3, "calendar") -> 2026-12-25   (the 28th, 27th and 26th
  are not business days; the walk back stops at the publication date)
- add_sla(2026-12-24, 2, "business") -> 2026-12-30   (the 25th and 28th are
  holidays)
