# LNR 6.2 (draft), section 12: Hold limits

DRAFT for consultation, release 6.2. Not approved. It has no standing until the register
shows it as approved and in force.

12.1 A member may have at most this many active holds: adult 20, child 5, senior 20, staff 30. A
new hold is allowed only while the member has fewer active holds than the limit.

12.2 A member may have at most one active hold on a laptop. A child may not place a hold on a
laptop: such a hold is not allowed (the answer is False, not an error).

12.3 active_holds and laptop_holds are counts (0.7). laptop_holds counts the laptop holds among
the active holds; more laptop holds than active holds is invalid input.

Function: hold_allowed(member_class, active_holds, item_type, laptop_holds=0) -> True or False

Examples:
- hold_allowed("adult", 14, "book") -> True
- hold_allowed("adult", 3, "laptop", 1) -> False
