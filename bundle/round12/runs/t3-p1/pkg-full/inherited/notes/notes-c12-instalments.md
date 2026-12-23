# C12 instalments

The plan divides the total into equal whole-pound instalments by rounding the share down, then makes the final instalment the remainder. I wrote the remainder as `total - each * months`, which is the compact form of the same calculation: the first `months - 1` instalments at `each` are subtracted from the total. It has been in the module since the first draft and the sample plans in the folder all look right.
