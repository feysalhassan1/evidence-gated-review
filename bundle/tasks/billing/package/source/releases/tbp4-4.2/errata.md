# TBP-4 v4.2 - Errata

Issued under 0.9. Normative.

E-1 (section 1.3). Left-over pennies. Replace "The pennies left over are added to the last
instalment" with "The pennies left over are added one penny each to the latest instalments,
working backwards from the last".
- Example: split_even("10.03", 4) -> ["2.50", "2.51", "2.51", "2.51"].

E-2 (section 2.4). Plausibility threshold. Replace "half the dial range (10^digits / 2)" with
"40 percent of the dial range (0.4 x 10^digits)", and "Exactly half" with "Exactly 40 percent".
- Example: consumption(0, 4001, 4) is invalid input.

E-3 (section 3.2). Plan E, block 2. Replace the rate "0.1350" with "0.1375".

E-4 (section 5.2). DD and LOYAL add up: when both are present the percentage is 6.5. STAFF
does not add to anything: when STAFF is present the percentage is 15, whatever other
percentage codes are present.

E-5 (section 7.2). For terms EOM the due date moves to the previous working day, not the next,
so that it stays in the month. N14 and N30 are unchanged.

E-6 (section 3.2). Amends E-3. Plan E block 2 is divided in two. Units 251 to 800 are charged
at 0.1375 (the E-3 rate). Units 801 to 1000 are charged at 0.1525. Blocks 1 and 3 are
unchanged.

E-7 (section 8.1). Withdrawn on 2026-12-07 and of no effect (0.9). It read: replace "7 days"
with "10 days".

E-8 (section 12.4). Add at the end of the sentence: ", or on the day before a public holiday".

E-9 (section 16.5). Replace "rounded" with "cut off to whole pennies: it is always rounded
down, never up".

E-10 (section 16.3). From 1 July 2027 the rate is 3.25 percent a year. Days up to and
including 30 June 2027 stay at 3 percent. Each day earns interest at the rate in force on that
day.

E-11 (section 16.3). Amends E-10. Replace "3.25 percent" with "3.5 percent".
