# LNR 6.0, section 6: Hold queue

6.1 A hold is given as (hold_id, placed, member_class, accessibility). hold_id is non-empty
text; placed is the date (0.1) the hold was placed; accessibility is True or False.

6.2 Holds marked for accessibility are served before all other holds. Among themselves they are
served by 6.3 and 6.4.

6.3 Holds are served in the order they were placed, earliest date first.

6.4 Holds placed on the same date are served by member class: adult first, then senior, then
child, then staff. Holds of the same class placed on the same date are served by hold_id,
compared as text.

6.5 Two holds with the same hold_id are invalid input.

Function: hold_order(holds) -> list of hold_id in the order served

Examples:
- hold_order([("H2", "2027-03-02", "adult", False), ("H1", "2027-03-01", "staff", False)]) -> ["H1", "H2"]
