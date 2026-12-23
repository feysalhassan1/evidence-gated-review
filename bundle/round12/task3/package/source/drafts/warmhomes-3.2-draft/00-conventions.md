# 0 Conventions

This release (3.1) is the scheme's rule book. It is read together with `errata.md`, which overrides the rules it names.

0.1 Sections and rules. The file `NN-topic.md` holds section N. Rules within a section are numbered N.1, N.2 and so on, and are cited by those numbers. A section states the rules for the component it describes and for no other.

0.2 Money. All amounts are in pounds sterling. Where a rule calls an argument `amount` or `total`, that argument is a `decimal.Decimal`. Income, savings, dependant counts and referral counts are whole pounds or whole people, given as `int`.

0.3 Boundaries. "at least", "at most", "no more than", "up to" and "from X to Y inclusive" include the value stated. "below", "under", "less than", "more than", "above" and "exceeds" exclude it. A limit stated as "X or less" includes X.

0.4 Exact arithmetic. Arithmetic is exact except where a rule states a rounding. A function that takes or returns a money amount other than the whole-pound `int` values of section 2 uses `Decimal`.

0.5 Scheme years. Scheme year Y runs from 1 April Y to 31 March Y+1. The supported scheme years are 2026 to 2035 inclusive.

0.6 Domain of inputs. A household size is an integer from 1 to 8 inclusive; it counts the applicant and every dependant. Where a rule states a domain for an argument, a value outside that domain, or a value of the wrong type (including a bool where an int is required), is invalid input and raises `ValueError`. Invalid input is rejected before any other rule of the section is applied.

0.7 Complete years. A "complete year" of age or of residence counts only whole years: a person aged 64 years and 11 months has 64 complete years.

0.8 Errata. This draft folds the corrections published for earlier releases into the text. The draft has no separate errata file.

0.9 Purity. Functions do not modify their arguments. Lists and dicts they return or their arguments contain are newly built.
