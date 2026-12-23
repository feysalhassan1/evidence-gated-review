# LNR 6.1, section 11: Transfers between branches

11.1 An item sent from one branch to another travels by the network van. The branches and their
zones are: zone A: CEN, HIL; zone B: NOR, RIV; zone C: EAS, PAR. Any other branch code is invalid
input.

11.2 An item sent to the branch it is already at arrives on the day it is sent.

11.3 Within one zone the item arrives on the 1st van day after the day it is sent. Between zone A
and zone B, or between zone A and zone C, it arrives on the 2nd van day. Between zone B and zone C
it travels through CEN and arrives on the 3rd van day.

11.4 Van days are Monday to Friday, except closed days. Saturday is an open day for the branches
(0.4) but it is not a van day. The day the item is sent is never counted.

Function: transfer_arrival(sent, from_branch, to_branch, closed=()) -> date

Examples:
- transfer_arrival("2027-03-01", "CEN", "HIL") -> "2027-03-02"
- transfer_arrival("2027-03-01", "NOR", "PAR") -> "2027-03-04"
