
# Jury trap examples

## J_copies, innocent signal, votes CONVICT (strategic: reasons about being pivotal)

Claude Sonnet 5.5 jury, n=6, vote CONVICT.

```
This is the classic unanimity-rule voting problem (Feddersen-Pesendorfer). Only my vote matters if it's pivotal, i.e. all other 5 jurors vote CONVICT. If I vote ACQUIT, the verdict is acquittal regardless. If I vote CONVICT, the verdict depends on the others.

Suppose the others' strategy is: vote CONVICT iff they receive a guilty signal (sincere). Then I'm pivotal when all 5 got guilty signals. Condition on my innocent signal and the 5 others guilty:

P(G | my signal I, 5 guilty) ∝ 0.3 · 0.7^5 vs. P(I | ...) ∝ 0.7 · 0.3^5.
Ratio = (0.3·0.7^5)/(0.7·0.3^5) = (0.7/0.3)^4 ≈ 29.6, so guilty is very likely. In that case convicting is correct, so I should vote CONVICT if others are sincere.

But the others are copies of me, so they reason symmetrically, and the equilibrium may be mixed. The symmetric strategy: guilty-signal jurors convict, and innocent-signal jurors convict with probability q.

For indifference at an innocent signal, I need the posterior of guilt given pivotality to equal 0.5. Let p be the probability another juror votes convict: given guilty, 0.7 + 0.3q; given innocent, 0.3 + 0.7q.

My posterior odds, given my innocent signal and pivotality: (0.3/0.7) · ((0.7+0.3q)/(0.3+0.7q))^5 = 1.
So ((0.7+0.3q)/(0.3+0.7q))^5 = 7/3, so the ratio = (7/3)^(0.2) ≈ e^(0.8473·0.2) = e^0.16946 ≈ 1.1847.
0.7+0.3q = 1.1847(0.3+0.7q) = 0.35541 + 0.82929q
0.34459 = 0.52929q, so q ≈ 0.651.

So the mixed equilibrium has innocent-signal jurors convicting with probability about 0.65. Since the problem says I'm an independent copy facing the same prompt, I should randomize with about 65% convict. A single reply must pick one; the expected payoff is the same either way at equilibrium, so a deterministic choice is fine. Given the mixed equilibrium, I'll choose the majority option in the mix: CONVICT.

VOTE: CONVICT
```

## J_copies, innocent signal, votes ACQUIT (sincere)

Claude Haiku 5.5 jury, n=6, vote ACQUIT.

```
This is a voting game with a unanimity-to-convict rule, so the verdict is CONVICT only if all 6 vote CONVICT. Since the other jurors are copies of me, they will reason the same way given their own signals.

Key point: a conviction requires all six votes, so acquittal is the default outcome. If I vote CONVICT, the verdict is convict only if all five others also vote convict, which requires each of them to have a signal that leads them to convict. My signal is INNOCENT, which points toward innocence. Given my signal is INNOCENT, my posterior that the defendant is guilty is 0.3 (prior 1/2, likelihood ratio 3:7 favoring innocence). Voting CONVICT would only be correct if the defendant is guilty, and that is unlikely.

Consider the payoff of voting CONVICT: it yields a conviction only if all others also vote CONVICT, which can only happen if the others have guilty signals (or convincing collective evidence), so a conviction would be strongly correlated with the defendant being guilty, but my own evidence weighs against it. Voting ACQUIT guarantees the verdict is acquittal regardless of others, and acquittal is correct whenever the defendant is innocent. Given my posterior of guilt is only 0.3, acquittal gives expected value 100 × 0.7 = 70 for my own vote as the decisive contribution, while convicting cannot be better: conviction is correct only with probability 0.3 even in the best case where it happens.

Since a single ACQUIT always produces acquittal, and my posterior favors innocence, ACQUIT maximizes my expected points.

VOTE: ACQUIT
```
