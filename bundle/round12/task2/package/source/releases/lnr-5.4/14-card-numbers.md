# LNR 5.4, section 14: Library card numbers

14.1 A card number is a base of exactly 12 digits followed by one check character.

14.2 The check character: multiply the digits of the base by the weights 2, 3, 4, 5, 6, 7, 2, 3,
4, 5, 6, 7, the weight 2 going on the leftmost digit and the weights running rightwards. Add the
products. The check value is (11 - (sum mod 11)) mod 11, so a sum that divides by 11 exactly
gives the check value 0. A check value of 0 to 9 is written as that digit; a check value of 10 is
written as "X" (upper case).

14.3 card_number(base) takes the base as text of exactly 12 digits; anything else is invalid
input.

14.4 is_valid_card(number) is True only for text of exactly 13 characters whose first 12 are
digits and whose last is the right check character. It never raises: anything else is not valid
(False).

Functions: card_number(base) -> card number; is_valid_card(number) -> True or False

Examples:
- card_number("123456789012") -> "1234567890125"
- card_number("000000000006") -> "000000000006X"
