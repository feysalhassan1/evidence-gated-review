## 1. Severity banding

1.1 The input is a CVSS v3.x base score: a number from 0.0 to 10.0 inclusive.
A score below 0, above 10, or NaN is invalid input.

1.2 The score is rounded (0.2) before banding.

1.3 Bands:

| Rounded score | Band |
|---|---|
| 0.0 | none |
| 0.1 - 3.9 | low |
| 4.0 - 6.9 | medium |
| 7.0 - 8.9 | high |
| 9.0 - 10.0 | critical |

1.4 Known-exploited uplift. If the vulnerability is on the known-exploited
list, the band is raised one step: low -> medium, medium -> high,
high -> critical. critical stays critical. none stays none.

Function: severity_band(cvss, exploited=False) -> str

Examples:
- severity_band(3.95) -> "medium"   (3.95 rounds to 4.0)
- severity_band(6.9, exploited=True) -> "high"
- severity_band(0.0, exploited=True) -> "none"
- severity_band(10.1) -> ValueError
