## 10. Payment reference

10.1 An account number is text of exactly 9 digits. Anything else is invalid input.

10.2 Check digit. Multiply the nine digits by the weights 3, 7, 1, 3, 7, 1, 3, 7, 1, the first
weight on the last (rightmost) digit, working leftwards. Add the products. The check digit is
(10 - (sum mod 10)) mod 10.

10.3 reference(account) is the account number followed by its check digit: text of 10 digits.

10.4 is_valid(reference) is True where reference is text of exactly 10 digits whose last digit
is the check digit of the first nine, and False otherwise. is_valid never raises: anything that
is not a well-formed reference is simply not valid.

Functions: reference(account) -> text; is_valid(reference) -> True or False

Examples:
- reference("300000003") -> "3000000038"
- reference("712934656") -> "7129346569"
