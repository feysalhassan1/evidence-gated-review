# 4 Priority points

4.1 `priority_points(age, has_children, has_disability, years_resident)` returns an integer priority score. `age` and `years_resident` are integers of 0 or more. Any other value of either raises `ValueError`.

4.2 Age points. One point for each year of age from 55 to 74 inclusive: age 55 gives 1 point and age 74 gives 20 points. Age 75 or more gives 20 points. Age below 55 gives 0 points.

4.3 Children. 10 points where `has_children` is true, otherwise 0 points.

4.4 Disability. 8 points where `has_disability` is true, otherwise 0 points.

4.5 Residence. 2 points for each complete year of residence, up to a maximum of 10 points: 0 years gives 0 points, 1 year gives 2 points, and 5 or more years gives 10 points.

4.6 The score is the sum of the four parts in 4.2 to 4.5.
