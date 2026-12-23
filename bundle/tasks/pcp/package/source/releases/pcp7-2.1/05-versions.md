## 5. Minimum-version gate

5.1 A package version has the form [epoch:]version[-release], for example
2:1.14.3-7, 1.14 or 0:3.2.1-12.

5.2 epoch is a non-negative integer. If it is absent it is 0. The higher
epoch always wins, whatever the version and release say.

5.3 version and release are dot-separated lists of non-negative integers
(1.14.3, 7, 12.1). Segments are compared numerically, left to right. A
missing trailing segment counts as 0: 1.14 equals 1.14.0, and 1.14 is lower
than 1.14.1.

5.4 release is compared only when epoch and version are equal and both sides
have a release. If either side has no release, the releases count as equal.

5.5 meets_minimum(installed, minimum) is True when installed is greater than
or equal to minimum under 5.2 - 5.4.

5.6 An empty string, a segment that is not a non-negative integer, an empty
segment (1..2), or more than one ":" or more than one "-" is invalid input
(0.4).

Function: meets_minimum(installed, minimum) -> bool

Examples:
- meets_minimum("1.14", "1.14.0") -> True
- meets_minimum("1:0.9", "2.0") -> True
- meets_minimum("1.14.3-7", "1.14.3-10") -> False
- meets_minimum("1.14.3", "1.14.3-10") -> True
- meets_minimum("1.9", "1.10") -> False
