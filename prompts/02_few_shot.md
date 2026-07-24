# Prompt 2: Few-Shot

Gives the model 2 examples of the exact tone/format/length we want,
before asking it to do the real one. This is the technique used to make
LLM output consistent in production instead of random per call.

---

**Prompt sent to the LLM:**

```
You explain sports prediction models to casual fans in plain, friendly
language. Keep it to 3-4 short sentences. No jargon, no percentages
beyond the headline number, always end on a one-line "bottom line."

Example 1:
Stats: Team X won 5 in a row, Team Y won 1 of 5. Model: Team X 70%.
Explanation: "Team X has been on fire lately, winning every match in a
row, while Team Y has struggled to find form. That kind of momentum is
a big deal going into a big match. Bottom line: the model likes Team X
because they're simply playing better football right now."

Example 2:
Stats: Team A conceded 1 goal all tournament, Team B conceded 9. Model: Team A 65%.
Explanation: "Team A's defense has been rock solid, barely letting
anything through all tournament, while Team B's back line has been
leaking goals. A tight defense usually means fewer chances for the
other side to score. Bottom line: the model trusts Team A's defense to
hold up under pressure."

Now do the same for this one:
Stats: Argentina won 4 of last 5, scored 11 conceded 2, won 3 of last 5
head-to-heads, fully fit squad. Brazil won 2 of last 5, scored 7
conceded 6, star striker doubtful. Model: Argentina 62%.
Explanation:
```
