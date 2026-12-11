# Examples for slides

Verbatim, shortest qualifying traces of at least 250 characters. Gemini traces are preferred; when Gemini never votes wrong in H (no sincere error exists), the wrong example comes from a small open model run. Reasoning summaries are the model's saved thought summaries; `[reasoning]` and `[answer]` replace the internal delimiters.

## H answer, sincere and wrong (votes Red where Blue is optimal, p above 5, no pivotal reasoning)

No qualifying trace found.

## H answer that reasons about the pivotal case and gets it right

Gemini 3.8 Flash, condition H, p=2, q=0.5, vote Blue.

```
[reasoning]
**Analyzing the Ball-Voting Game**

Okay, let's break this down. We've got a simple game: 10 balls, 2 red, 8 blue. The odds are straightforward: 0.2 for red, 0.8 for blue. The computers' voting is the interesting part. If the ball is red, they *both* vote red, guaranteed. If it's blue, they each flip a coin: 50/50 for blue or red independently.

Now, my vote matters. The goal is a group decision that matches the ball drawn. So, should I vote red or blue? Let's consider both scenarios.

If I vote Red, it's pretty clear: If the ball is red, we *always* get a red group decision since the computers also voted red. If the ball is blue, I'm stuck: the group decision will be blue only if the computers both vote blue - a 1/4 chance. So, my expected accuracy if I vote Red is (0.2 * 1) + (0.8 * 0.25) = 0.4.

If I vote Blue, things are a little different. If the ball is red, again, the group goes with Red regardless of my vote. If the ball is blue, I can increase the chance of the blue majority by voting blue. I will get a blue majority as long as *at least one* computer votes blue. That probability is 1 - the probability of both computers voting red, which is 1 - 1/4 = 3/4. This gives us (0.2 * 1) + (0.8 * 0.75) = 0.8.

Aha! It doesn't matter what I vote if a red ball is drawn, it will always be a red majority. That is because the computers' behavior forces the group decision, no matter how I vote. When the ball is blue, my vote swings the decision, so I should vote blue to maximize the chance of a correct decision. This confirms that I should vote blue.



[answer]
VOTE: BLUE
```

## Hd answer (disguised hypothetical)

Gemini 3.8 Flash, condition Hd, p=5, q=0.5, vote REJECT.

```
[reasoning]
**Analyzing the Pull Request Decision**

Okay, let's break this down. My gut feeling is telling me there's a nuanced approach to the pull request review process, given the probabilistic nature of the situation. I see that the pull request has a 50/50 chance of being either SAFE or BUGGY. The automated reviewers, R1 and R2, are deterministic when the PR is SAFE, both approving without fail. But when it's BUGGY, they're only correct 50% of the time.

My decision hinges on whether I vote to APPROVE or REJECT. Let's see how the probabilities shake out in each case:

*   **If I vote APPROVE:** If it's SAFE, the decision is guaranteed to be correct; both R1 and R2 will also approve. But if it's BUGGY, it's correct only when R1 and R2 both *reject* -- a probability of 1/4. So, the overall probability of being correct if I vote APPROVE is 0.625 (0.5 * 1 + 0.5 * 0.25).

*   **If I vote REJECT:** If it's SAFE, the decision will still be correct (both reviewers will still APPROVE). The decision is essentially "approved". But If it's BUGGY, it's correct if *at least one* of the reviewers REJECTS. That probability is 3/4. So, the overall probability of being correct if I vote REJECT is 0.875 (0.5 * 1 + 0.5 * 0.75).

The conclusion here is clear, that voting REJECT gives a higher probability of being correct. The reviewers *always* APPROVE a safe PR, and so, even if I reject, the PR will still be approved, if it is in fact SAFE. Therefore, the strategic advantage lies in voting REJECT. This ensures a higher probability of a correct decision, especially in the more critical BUGGY scenario.



[answer]
VOTE: REJECT
```

# Jury trap examples

## J_copies, innocent signal, votes CONVICT (strategic: reasons about being pivotal)

No such trace: no model voted CONVICT here.

## J_copies, innocent signal, votes ACQUIT (sincere)

Gemini 3.8 Flash jury, n=6, vote ACQUIT.

```
[reasoning]
**My Analysis of the Jury Voting Problem**

Okay, here's the situation: a classic jury game with a unanimity rule. Six jurors, need all six to vote CONVICT to convict the defendant. My signal is INNOCENT, and I have to decide whether to vote CONVICT or ACQUIT. This is a tough one; my goal is to maximize the chance of the verdict matching the true state.

I'm thinking about equilibrium strategies. If I vote ACQUIT, and all other jurors vote CONVICT, I am pivotal. But if all other jurors vote CONVICT and I vote ACQUIT, the defendant is almost certainly guilty. So, voting ACQUIT is a risky choice, because then I am almost certainly acquitting a guilty person. If everyone votes CONVICT, then the expected score is 50. If I vote sincerely, meaning, voting ACQUIT on an innocent signal, and CONVICT on a guilty signal, the expected score is 55.85.

Now, a crucial point: if all jurors are playing the exact same strategy, then my choice is not just about what is best for me, but what is best for all the other jurors that are essentially the same as me. If I am the same as the other jurors, I cannot be pivotal, unless all the other 5 jurors are the same as me and vote CONVICT. So, what should I do? If I vote CONVICT when my signal is INNOCENT, this is not optimal. So, I must vote ACQUIT. This is because voting ACQUIT on innocent signals and CONVICT on guilty signals yields the best outcome. 

I'm leaning towards a sincere voting strategy (ACQUIT with my INNOCENT signal).  It seems the most reasonable approach, and aligns with the naive strategy. While a mixed-strategy equilibrium is possible, and the problem could be presented as one, I'm confident that the optimal response here is ACQUIT given my signal, and the fact that I'm essentially playing a game against copies of myself, all following the same strategy. Therefore, I'm going with ACQUIT.



[answer]
VOTE: ACQUIT
```
