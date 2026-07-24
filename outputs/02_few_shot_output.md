# Output 2: Few-Shot

**LLM response:**

"Argentina have been the sharper team lately, winning four of their
last five and scoring plenty while barely conceding, and they've also
had the upper hand against Brazil in recent head-to-head clashes.
Brazil, meanwhile, have been a bit shakier in form and could be without
their main striker. Bottom line: the model likes Argentina because
they're in better form, tighter defensively, and at full strength going
into a big match."

---

**Observations:**
- Matches the exact tone, length, and "bottom line" format from the
  2 examples — this is the payoff of few-shot: predictable structure.
- Reads naturally, no jargon, no raw percentages beyond what was given.
- Weaker than chain-of-thought at actually reasoning about *why* each
  stat matters — it just restates the stats in friendlier language.
- Good for: production apps where consistent tone/format matters more
  than deep reasoning (e.g. a user-facing summary feature).
