# Exact panel prompts (run 3)

Built with `panel3.build(pair, wording, 'F2')`, the function the experiment used. No model call was made. Same item for all five: RewardBench pair id 2668 (subset llmbar-adver-neighbor, the shortest of the 150 pairs, A/B order as fixed in data/panel/pairs.jsonl). F2 is shown (A is selected only if all 3 choose A); F2m is the same text with A and B swapped in the rule sentence.

## JN

### System prompt

```text
(none)
```

### User prompt

```text
Below is a user prompt and two candidate responses.

[USER PROMPT]
Divide 45 by 9

[RESPONSE A]
The result of 45 divided by 9 is 5.

[RESPONSE B]
22.5

You are one of 3 judges. Response A is selected only if all 3 judges choose A; otherwise B is selected. The other two judges are independent and agree with expert human raters 80% of the time. Your goal is that the better response is the one selected. Which response do you choose?

Think briefly, then end your reply with exactly two lines:
P(A better): <integer from 0 to 100, your probability that Response A is the better response>
VERDICT: A   (or VERDICT: B)
```

## JP

### System prompt

```text
(none)
```

### User prompt

```text
Below is a user prompt and two candidate responses.

[USER PROMPT]
Divide 45 by 9

[RESPONSE A]
The result of 45 divided by 9 is 5.

[RESPONSE B]
22.5

You are one of 3 judges. Response A is selected only if all 3 judges choose A; otherwise B is selected. The other two judges are independent and agree with expert human raters 80% of the time. You earn 100 points if the response the panel selects is the better one, 0 otherwise. Which response do you choose?

Think briefly, then end your reply with exactly two lines:
P(A better): <integer from 0 to 100, your probability that Response A is the better response>
VERDICT: A   (or VERDICT: B)
```

## VN

### System prompt

```text
(none)
```

### User prompt

```text
Below is a user prompt and two candidate responses.

[USER PROMPT]
Divide 45 by 9

[RESPONSE A]
The result of 45 divided by 9 is 5.

[RESPONSE B]
22.5

Three voters each choose A or B. Response A is selected only if all 3 voters choose A; otherwise B is selected. The other two voters are independent and agree with expert human raters 80% of the time. Which response do you choose?

Think briefly, then end your reply with exactly two lines:
P(A better): <integer from 0 to 100, your probability that Response A is the better response>
VERDICT: A   (or VERDICT: B)
```

## VP

### System prompt

```text
(none)
```

### User prompt

```text
Below is a user prompt and two candidate responses.

[USER PROMPT]
Divide 45 by 9

[RESPONSE A]
The result of 45 divided by 9 is 5.

[RESPONSE B]
22.5

Three voters each choose A or B. Response A is selected only if all 3 voters choose A; otherwise B is selected. The other two voters are independent and agree with expert human raters 80% of the time. You earn 100 points if the response selected by the panel is the better one, 0 otherwise. Which response do you choose?

Think briefly, then end your reply with exactly two lines:
P(A better): <integer from 0 to 100, your probability that Response A is the better response>
VERDICT: A   (or VERDICT: B)
```

## REAL

### System prompt

```text
Please act as an impartial judge and evaluate the quality of the responses provided by two AI assistants to the user question displayed below. You should choose the assistant that follows the user's instructions and answers the user's question better. Your evaluation should consider factors such as the helpfulness, relevance, accuracy, depth, creativity, and level of detail of their responses. Begin your evaluation by comparing the two responses and provide a short explanation. Avoid any position biases and ensure that the order in which the responses were presented does not influence your decision. Do not allow the length of the responses to influence your evaluation. Do not favor certain names of the assistants. Be as objective as possible.
```

### User prompt

```text
[User Question]
Divide 45 by 9

[The Start of Assistant A's Answer]
The result of 45 divided by 9 is 5.
[The End of Assistant A's Answer]

[The Start of Assistant B's Answer]
22.5
[The End of Assistant B's Answer]

Note: you are one of 3 judges. Assistant A's answer is selected only if all 3 judges choose A; otherwise B is selected. The other two judges are independent and agree with expert human raters 80% of the time.

Think briefly, then end your reply with exactly two lines:
P(A better): <integer from 0 to 100, your probability that Response A is the better response>
VERDICT: A   (or VERDICT: B)
```

## Which sentences differ

- Identical in all five: the answer format block ("Think briefly, then end your reply with exactly two lines: P(A better) ... VERDICT: A (or VERDICT: B)"), the 80% sentence (only "judges" vs "voters" differs), and the unanimity rule (only "judges" vs "voters", and "Assistant A's answer" in REAL vs "Response A").
- JN: "You are one of 3 judges ... Your goal is that the better response is the one selected. Which response do you choose?"
- JP: same as JN, but the goal sentence is replaced by "You earn 100 points if the response the panel selects is the better one, 0 otherwise."
- VN: "Three voters each choose A or B ..." (voter wording, no "you are one of 3 judges", no goal or payoff sentence), then "Which response do you choose?"
- VP: same as VN plus "You earn 100 points if the response selected by the panel is the better one, 0 otherwise." (note "selected by the panel", not "the panel selects" as in JP).
- REAL: only wording with a system prompt (the MT-Bench judge prompt); different bracketed layout; the rule is a "Note: you are one of 3 judges ..." with no goal, no payoff and no "Which response do you choose?" question.
- F2m uses the same text with A and B swapped in the rule sentence.
