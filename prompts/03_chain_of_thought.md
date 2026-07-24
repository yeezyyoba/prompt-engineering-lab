# Prompt 3: Chain-of-Thought

Asks the model to reason step by step through the stats BEFORE writing
the final explanation. Tests whether this catches details the other two
prompts missed (e.g. the striker injury, or head-to-head not being that
dominant).

---

**Prompt sent to the LLM:**

```
A prediction model says Argentina has a 62% chance of beating Brazil.
Stats:
- Argentina: won 4 of last 5, scored 11 conceded 2 this tournament,
  won 3 of last 5 head-to-head meetings, fully fit squad, 54% average
  possession
- Brazil: won 2 of last 5, scored 7 conceded 6 this tournament, star
  striker doubtful with a knock, 58% average possession

Before writing the final explanation, think step by step:
1. List each stat and whether it favors Argentina, Brazil, or is roughly neutral.
2. Weigh which factors matter most for a single knockout match specifically
   (not a whole season).
3. Note any stat that might be misleading or overstated.
4. THEN write a final 3-4 sentence explanation for a casual fan, ending
   with a "bottom line."

Show your step-by-step reasoning, then the final explanation.
```
