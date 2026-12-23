# LNR 6.1, section 8: Lost items

Service desk consolidated copy: errata E-1 to E-3 are worked into this text.

8.1 A member who loses an item pays a replacement part and a processing fee.

8.2 The replacement part of a book, dvd or magazine is its price less 10 percent of the price for
each full year of the item's age, but never less than 40 percent of the price. The replacement
part is rounded (0.3). The replacement part of a laptop is its full price, whatever its age.

8.3 The processing fee is: book 5.00, dvd 5.00, magazine 2.00, laptop 20.00.

8.4 The price is an amount (0.2). The age is a count of full years (0.7).

Function: lost_charge(item_type, price, age_years) -> amount

Examples:
- lost_charge("book", "20.00", 3) -> "19.00"
- lost_charge("laptop", "600.00", 4) -> "620.00"
- lost_charge("book", "20.00", 7) -> "13.00"
