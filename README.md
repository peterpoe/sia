# SIA – Scrittura Industriale Automatica (Automatic Industrical Writing)

*AI-assisted Fiction is bad. But how far can we go without any human input? Turns out, it doesn't even start. Will update if RSI gets anywhere closer to "creativity."*

An experiment in automating [SIC (Scrittura Industriale Collettiva)](https://www.scritturacollettiva.org/), a collaborative-writing method used to produce a novel with 115 authors, as a multi-agent flow built on [CrewAI](https://crewai.com).

## How it works

In SIC, many writers fill in the same story card independently, and a composer merges the best parts of each version. SIA reproduces that loop with agents:

1. **Writer personas.** Each agent invents a literary backstory for a writer. Archived backstories are sampled as anti-examples, to push each run away from the previous ones.
2. **Story cards.** Each persona fills in the same card (currently the story's subject), in parallel.
3. **Composer.** A composer agent merges the versions, keeping the strongest material and discarding the rest, without adding ideas of its own.

Writers run on Claude Sonnet 4.5 (temperature 0.9), the composer on Claude Opus 4.6 (temperature 0.5). Outputs go to `forms/` and are archived in `archive/<timestamp>/`. The later stages (outline, characters, locations, style, draft, review) are stubbed in the flow but not implemented.

## Status

Stopped after the first two stages (February 2026). The loop works technically but falls short creatively. SIC ran on resistance: human writers misread the brief in productive ways and pushed their own ideas. Agents converge, even with very different personas, so the structure survives while the engine is gone.

## Run

Requires Python 3.10–3.13 and [uv](https://docs.astral.sh/uv/). Create a `.env` file:

```
ANTHROPIC_API_KEY=...
SIA_LANGUAGE=English
SIA_WORD_COUNT=2000
SIA_WRITERS_COUNT=3
```

Then:

```bash
crewai install
crewai run
```
