# Prompt Engineering Lab

A small hands-on exercise comparing 3 prompting techniques — plain,
few-shot, and chain-of-thought — on the same task: explaining a sports
prediction to a non-technical audience.

**Why this exercise:** every LLM-powered app (RAG, agents, structured
output) depends on writing prompts that reliably produce the output
format and quality you want. This tests which "lever" to pull when an
output isn't good: clarity, examples, or reasoning steps.

## Scenario

A toy prediction model gives Argentina a 62% chance of beating Brazil
in a World Cup semifinal, based on form, goals, head-to-head record,
and squad fitness. Full stats: [`data/match_stats.md`](data/match_stats.md).

Same task given to 3 different prompt styles:
- [`prompts/01_plain.md`](prompts/01_plain.md) → [`outputs/01_plain_output.md`](outputs/01_plain_output.md)
- [`prompts/02_few_shot.md`](prompts/02_few_shot.md) → [`outputs/02_few_shot_output.md`](outputs/02_few_shot_output.md)
- [`prompts/03_chain_of_thought.md`](prompts/03_chain_of_thought.md) → [`outputs/03_chain_of_thought_output.md`](outputs/03_chain_of_thought_output.md)

## Comparison

| | Plain | Few-Shot | Chain-of-Thought |
|---|---|---|---|
| Tone | Stiff, jargon-heavy | Natural, casual, on-brand | Natural, but longer |
| Format consistency | Unpredictable | High — matches examples exactly | Medium — reasoning section varies |
| Reasoning quality | Just lists stats | Restates stats nicely | Actually weighs and questions the stats |
| Cost/length | Short | Short | Longest (2x+ tokens) |
| Best for | Nothing really — worst of both worlds | User-facing features needing consistent tone | Cases where correctness/reasoning matters more than speed |

**What I learned:**

- The plain prompt technically had all the right facts but read like a
  stats printout — not something you'd actually ship to a user.
- Few-shot's biggest win wasn't "smarter" output, it was
  **consistency** — giving the model 2 examples locked in the exact
  tone and length I wanted every time. This is the fix for "sometimes
  the LLM gives a good answer, sometimes a bad one" in production.
- Chain-of-thought was the only one that caught that the head-to-head
  stat (3-2) looks convincing but is actually close to a coin flip, and
  that Brazil's higher possession doesn't offset their leakier defense.
  That's a real reasoning improvement, not just a style change — but it
  costs more tokens and takes longer.
- **Takeaway:** few-shot is the go-to for consistent user-facing tone;
  chain-of-thought is the go-to when the correctness of the reasoning
  itself matters (e.g. explaining a fraud flag, not a football score).
  Plain prompting is fine only for quick one-off exploration, not for
  anything shipped to a real user.

## Tools used

- Claude (Anthropic) — for generating and comparing outputs
- Markdown — for storing prompts/outputs
- Git + GitHub — version control and portfolio hosting
