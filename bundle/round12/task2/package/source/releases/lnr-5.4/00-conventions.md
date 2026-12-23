# LNR 5.4, section 0: Conventions

Lending Rules of the public library network (LNR), release 5.4. This section applies to every
other section of the release.

0.1 Dates. A date is given, and returned, as text in the form YYYY-MM-DD ("2027-03-01"). Text
that is not a real calendar date in exactly that form, or a value that is not text, is invalid
input.

0.2 Amounts. An amount of money is given as text made of one or more digits, optionally followed
by a decimal point and one or two digits ("4", "4.5", "4.50"), or as an integer (4). Unless a
section says otherwise an amount is not negative. A float is not an amount. An amount is returned
as text with exactly two decimal places ("4.50", "0.00").

0.3 Rounding. Where a section says "rounded", the amount is rounded to whole cents, a half cent
going up: 2.345 -> 2.35, 2.344 -> 2.34. Nothing is rounded before the step that says so.

0.4 Open days. Branches are open Monday to Friday. Saturday and Sunday are not open days (on Saturday
branches take returns only). A day on which
the network is closed (a closed day) is not an open day. Closed days are passed to a function as
a list, tuple or set of dates (0.1); anything else is invalid input.

0.5 Counting days. "N days after D" is the date N calendar days later than D. "The Nth open day
after D" counts the open days that come after D; D itself is never counted, whether or not it is
an open day.

0.6 Item types and member classes. An item type is one of "book", "dvd", "magazine", "laptop".
A member class is one of "adult", "child", "senior", "staff". Both are lower-case text; anything
else is invalid input.

0.7 Counts. A count (of items, holds, renewals or years) is a whole number, 0 or more, given as
an integer. True and False are not numbers.

0.8 Invalid input. A function raises ValueError for input outside the domains this release
defines. It never guesses and never corrects the input.

0.9 Errata. errata.md is part of this release. An erratum overrides the text it names. Where two
errata conflict, the one with the higher number governs.
