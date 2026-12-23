# 1 Eligibility

1.1 `is_eligible(age, annual_income, has_children, dwelling)` reports whether an applicant qualifies for the grant. `age` is an integer of 0 or more and `annual_income` is an integer of 0 or more. Any other value of either raises `ValueError`.

1.2 `dwelling` must be exactly one of the strings "house", "bungalow", "flat" or "caravan". Any other value, including a different spelling or a different case, raises `ValueError`.

1.3 The applicant is eligible when any one of conditions (a), (b) and (c) holds:
(a) `age` is 65 or more;
(b) `annual_income` is £25,000 or less;
(c) `has_children` is true and `annual_income` is £32,000 or less.

1.4 Caravan restriction. Where `dwelling` is "caravan", only condition (a) can make the applicant eligible; conditions (b) and (c) are ignored.

1.5 Otherwise the applicant is not eligible.
