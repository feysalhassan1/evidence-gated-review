# PCP quick reference

Source: PCP-7 v2.2. Last edited 2026-05-12.

- Severity bands: none 0.0; low 0.1 - 3.9; medium 4.0 - 6.9; high 7.0 - 8.4; critical 8.5 - 10.0. Round half up to one decimal place first.

- Known-exploited uplift: the band goes up one step; critical stays critical.

- SLA days (tier 1 / tier 2 / tier 3): critical 5 / 7 / 14; high 10 / 14 / 30; medium 30 / 45 / 60; low 90 / 90 / 120.

- Clock basis: critical and high count calendar days; medium and low count business days.

- Patch windows: tier 1 Saturday 22:00 to Sunday 04:00; tier 2 Tuesday and Thursday 01:00 to 05:00; tier 3 every day 00:00 to 06:00. No patching on a holiday.

- Host score: 100 x passed weight / counted weight. Weights: critical 10, high 5, medium 2, low 1.

- Fleet score: weighted mean of the host scores, weights 3 / 2 / 1 by tier.
