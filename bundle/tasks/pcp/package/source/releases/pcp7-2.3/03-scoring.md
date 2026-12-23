## 3. Host compliance score

3.1 A scan yields findings. Each finding has a severity band (section 1) and
a status: "pass", "fail", "error", "waived" or "info".

3.2 Weights by severity: critical 10, high 5, medium 2, low 1, none 0.

3.3 Score = 100 x P / D, rounded (0.2), where
- P = sum of the weights of the findings with status pass
- D = sum of the weights of the findings with status pass, fail or error

3.4 waived and info findings are left out of both P and D. An error finding
(the check could not be evaluated) counts against the host exactly like a
fail.

3.5 If D is 0 the score is 100.0.

3.6 An unknown status or severity is invalid input (0.4).

Function: compliance_score(findings) -> float
findings is an iterable of mappings with the keys "severity" and "status".

Worked example. Findings: critical/pass, high/fail, medium/pass, low/error,
high/waived, low/info. P = 10 + 2 = 12. D = 10 + 5 + 2 + 1 = 18.
Score = 100 x 12 / 18 = 66.66... -> 66.7.
