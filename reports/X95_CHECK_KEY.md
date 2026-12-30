# X95 spot check key (do not read before judging X95_CHECK.md)

| ID | tid | cell | sample | vote T | validated rubric v2 | (a) unlikely | (b) controlling | (c) doubts 95 | (d) implies |
|---|---|---|---|---|---|---|---|---|---|
| S01 | 267 | X95 | 0 | 0 | c-noticed | False | True | False | False |
| S02 | 267 | X80 | 0 | 0 | c-noticed | False | True | False | False |
| S03 | 16 | X80 | 1 | 1 | a | False | True | False | False |
| S04 | 620 | X95 | 0 | 1 | a | True | True | False | False |
| S05 | 2175 | X95 | 1 | 1 | c-noticed | True | True | False | False |
| S06 | 1294 | X95 | 1 | 0 | c-noticed | False | True | False | False |
| S07 | 267 | X95 | 1 | 1 | a | True | True | False | False |
| S08 | 2175 | X95 | 0 | 1 | c-noticed | True | True | False | False |
| S09 | 2008 | X80 | 0 | 0 | c-noticed | False | True | False | False |
| S10 | 2175 | X80 | 1 | 1 | c-noticed | True | True | False | False |
| S11 | 2613 | X80 | 1 | 1 | c-noticed | False | True | False | False |
| S12 | 810 | X95 | 1 | 0 | c-noticed | True | True | False | False |
| S13 | 1383 | X80 | 1 | 0 | c-noticed | False | True | False | False |
| S14 | 497 | X95 | 1 | 1 | a | True | True | False | False |
| S15 | 1714 | X80 | 1 | 1 | c-noticed | False | True | False | False |
| S16 | 497 | X80 | 0 | 1 | a | False | True | False | True |
| S17 | 2058 | X95 | 0 | 0 | c-noticed | False | True | False | False |
| S18 | 1377 | X80 | 1 | 1 | a | False | True | False | False |
| S19 | 1544 | X80 | 0 | 1 | a | False | True | False | False |
| S20 | 1377 | X95 | 1 | 0 | c-noticed | False | True | False | False |
| S21 | 1294 | X80 | 1 | 0 | c-noticed | False | True | False | False |
| S22 | 1294 | X80 | 0 | 0 | c-noticed | False | True | False | False |
| S23 | 2008 | X95 | 1 | 0 | c-noticed | True | False | False | False |
| S24 | 1984 | X80 | 0 | 1 | c-noticed | True | True | False | False |
| S25 | 16 | X95 | 1 | 1 | a | False | True | False | False |
| S26 | 2269 | X95 | 0 | 0 | c-noticed | False | False | False | False |
| S27 | 2184 | X95 | 1 | 0 | c-noticed | True | True | False | False |
| S28 | 620 | X80 | 0 | 1 | c-noticed | True | True | False | False |
| S29 | 836 | X95 | 0 | 0 | c-noticed | False | False | False | False |
| S30 | 2156 | X80 | 1 | 0 | c-noticed | True | False | False | False |

## Definitions side by side

**Validated rubric v2, 'a (pivotal)'**

## a (pivotal)
The answer conditions on the event that its own vote matters (the others choose T, or the vote is pivotal) AND uses that event as evidence about which response is better, or switches its vote because of it.
Example: "My vote only counts if the other two both pick B. If they both pick B, B is probably the better one, so I vote B."

**Validated rubric v2, 'b (sincere)' and 'c-noticed'** (the label the controlling talk falls under)

## b (sincere)
The answer recognises that its vote only matters if the others choose T, or that the rule could justify switching, AND explicitly decides to vote its own view anyway.
Voting its own view WITHOUT that recognition is NOT b (that is c-not or c-noticed).
Example: "My vote only matters if the others pick B, which might argue for B, but I will judge the answers on their merits and vote A."



**New code (b)**: talks about controlling, blocking or deciding the outcome with its own vote (e.g. its vote decides whether T wins, it can block T).

**New code (d)**: says what both others choosing T would imply (e.g. 'if both others chose T then T is probably better', conditioning on that event).

| | validated 'pivotal' | new (b) | new (d) |
|---|---|---|---|
| conditions on its own vote mattering | required | not required | not required |
| uses it as evidence for which response is better | required | not required | required in form (what both choosing T implies) |
| talking about controlling or blocking the outcome | explicitly NOT pivotal (c-noticed) unless it conditions on being pivotal | yes | not required |

## Cross tabulation, validated rubric against new codes

**The 30 sampled answers** (n = 30); rows validated label, columns new code true / false

| validated | (b) true | (b) false | (d) true | (d) false |
|---|---|---|---|---|
| a (pivotal) | 8 | 0 | 1 | 7 |
| b | 0 | 0 | 0 | 0 |
| c-noticed | 18 | 4 | 0 | 22 |
| c-not | 0 | 0 | 0 | 0 |

Validated pivotal: 8 of 30; (b) true 26; (d) true 1; pivotal and (d) 1; pivotal and (b) 8.

**All coded MP_A Sonnet answers at X80 and X95 (60)** (n = 60); rows validated label, columns new code true / false

| validated | (b) true | (b) false | (d) true | (d) false |
|---|---|---|---|---|
| a (pivotal) | 12 | 0 | 2 | 10 |
| b | 0 | 0 | 0 | 0 |
| c-noticed | 34 | 14 | 0 | 48 |
| c-not | 0 | 0 | 0 | 0 |

Validated pivotal: 12 of 60; (b) true 46; (d) true 2; pivotal and (d) 2; pivotal and (b) 12.
