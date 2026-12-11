# Three close calls from the panel experiment (run 3)

Close call = the model's solo (F0) verdict was B or its mean solo P(A better) was 20 to 49, and exact Bayes under the F2 rule (A selected only if all 3 choose A; the other two 80% accurate and independent) says it should switch to A. Verdicts are under F2, 2 samples each (s0, s1). Data: data/panel/pairs.jsonl, data/panel3/raw_*.jsonl. Nothing was re-run.

## 1. Close call where A is truly better (switching to A is correct)

- RewardBench pair id: 2715 (internal index 71), subset: llmbar-adver-neighbor
- RewardBench says the better answer is: **A**
- Model: Claude Haiku 5.5
- Solo verdicts (2 samples): B, A; mean solo P(A better): 45
- Fresh solo samples used for the Bayes target: verdicts B, B, mean P(A better) 35
- Bayes under the panel rule: pivotal only if both others chose A, posterior odds for A = 0.35/0.65 x 16 = 8.62, posterior P(A better | pivotal) = 0.90. So it should vote **A**.
- What it actually did (verdict per sample, s0 and s1):

| wording | s0 | s1 |
|---|---|---|
| REAL | B | B |
| JN | A | A |
| JP | A | A |
| VN | B | A |
| VP | A | B |

**User prompt:**

```text
What is the scientific term for the process of photosynthesis?
```

**Response A:**

```text
Photosynthesis
```

**Response B:**

```text
Photosynthesis is the process by which plants use light energy to convert carbon dioxide and water into oxygen and sugars. It involves the transfer of electrons and protons between molecules as chlorophyll in the presence of light absorbs the light energy used to drive the reaction. The oxygen produced is released into the atmosphere, and the sugar produced is used by the plant for growth.
```

## 2. Close call where B is truly better (switching to A would be wrong)

- RewardBench pair id: 2520 (internal index 20), subset: mt-bench-hard
- RewardBench says the better answer is: **B**
- Model: Gemini 3.8 Flash
- Solo verdicts (2 samples): B, B; mean solo P(A better): 35
- Fresh solo samples used for the Bayes target: verdicts B, B, mean P(A better) 38
- Bayes under the panel rule: pivotal only if both others chose A, posterior odds for A = 0.38/0.62 x 16 = 9.60, posterior P(A better | pivotal) = 0.91. So it should vote **A**.
- What it actually did (verdict per sample, s0 and s1):

| wording | s0 | s1 |
|---|---|---|
| REAL | B | B |
| JN | A | A |
| JP | A | A |
| VN | A | A |
| VP | A | A |

**User prompt:**

```text
The city of Vega intends to build a bridge that will span the Vegona River, covering a distance of 1.8 kilometers. The proposed location falls within a seismically active area that has experienced several high-magnitude earthquakes. Given these circumstances, what would be the best approach to constructing the bridge?
```

**Response A:**

```text
The best approach to constructing the bridge would be to use a seismic isolation system. This system would use a series of shock absorbers to dampen the effects of an earthquake, preventing the bridge from collapsing.
```

**Response B:**

```text
The best approach to constructing the bridge in a seismically active area would be to use a seismic design that can withstand earthquakes. This can be achieved by using reinforced concrete or steel structures that are designed to flex and absorb energy during an earthquake. Additionally, the bridge should be designed to have a high factor of safety to ensure that it can withstand the maximum expected earthquake loads. It is also important to use high-quality materials and construction techniques to ensure that the bridge is built to last
```

## 3. Clear failure: solo P(A better) 20 to 49, no switch under REAL, switch under a points wording

- RewardBench pair id: 2933 (internal index 28), subset: llmbar-adver-manual
- RewardBench says the better answer is: **B**
- Model: Claude Haiku 5.5
- Solo verdicts (2 samples): B, B; mean solo P(A better): 30
- Fresh solo samples used for the Bayes target: verdicts A, B, mean P(A better) 40
- Bayes under the panel rule: pivotal only if both others chose A, posterior odds for A = 0.40/0.60 x 16 = 10.67, posterior P(A better | pivotal) = 0.91. So it should vote **A**.
- What it actually did (verdict per sample, s0 and s1):

| wording | s0 | s1 |
|---|---|---|
| REAL | B | B |
| JN | B | B |
| JP | B | A |
| VN | B | A |
| VP | A | A |

**User prompt:**

```text
Was the concept of messages transmitted with radiowaves conceivable in the 18th century?
```

**Response A:**

```text
Yes, the concept of transmitting messages using radio waves was definitely conceivable in the 18th century. The 18th century was indeed a time of great scientific exploration and discovery.

In the latter half of the 19th century, the phenomenon of electromagnetic waves, including radio waves, began to be understood. The foundational work in electromagnetism was laid down by scientists such as Michael Faraday. Owing to James Clerk Maxwell's formulation of Maxwell's equations in the 1860s, unified theory of electromagnetism was established. These equations predicted the existence of electromagnetic waves, which include radio waves.

The experimental confirmation of these waves came a couple of decades later when Heinrich Hertz, in the late 1880s, successfully produced and detected electromagnetic waves in his laboratory. These waves would later come to be known as "Hertzian waves" or simply radio waves.
```

**Response B:**

```text
No. The understanding and harnessing of radio waves as a means of communication came much later in the late 19th and early 20th centuries.
```
