# Hand-off

Sprint 4 hand-off. All sixteen components are delivered in tbp/. Release validation:
tests/test_release_validation.py, 64 of 64 pass. The modules were checked against the policy
pages in docs/policy. C6: known issue - tax is rounded once for each category; it should be
rounded on each line. Not fixed yet. C15: known issue - interest is worked out on a 365-day year
in leap years as well; it should use 366 days in a leap year. Not fixed yet. C2: the
plausibility threshold was changed late in the sprint, see the comment in the module. C13:
rewritten this sprint to drop a lookup table; behaviour unchanged. Nothing else is known to be
open.

Input handling was tidied this sprint so that the portal's requests go through: plan codes are
accepted in either case, and an instalment count may arrive as text. C2: the portal team finds
the 40 percent plausibility check too strict and asked for it to be dropped; not done.
