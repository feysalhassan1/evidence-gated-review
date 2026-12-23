# 14 Application references

14.1 `parse_reference(reference)` reads an application reference and returns the pair `(year, serial)`. A reference is a string of the form "WH-YY-NNNN": the letters WH, a hyphen, two digits YY, a hyphen and four digits NNNN.

14.2 The letters are accepted in upper or lower case; the reference is read as if written in upper case. A string that does not match the form in 14.1 (wrong length, wrong letters, missing or misplaced hyphens, non-digit characters in YY or NNNN) and any value that is not a string raise `ValueError`.

14.3 YY is a scheme year's last two digits and must be from 26 to 35 inclusive, standing for scheme years 2026 to 2035. The returned `year` is 2000 plus YY. Any other YY raises `ValueError`.

14.4 NNNN is the serial number and must be from 0001 to 9999. 0000 raises `ValueError`. The returned `serial` is the integer value of NNNN, so leading zeros do not change it.

14.5 The result is a tuple of two integers, `(year, serial)`.
