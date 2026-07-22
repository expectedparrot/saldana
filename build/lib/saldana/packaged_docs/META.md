---
name: saldana
description: >
  Convert interview transcripts into a labeled persona panel for follow-up
  LLM-agent studies. Synthesizes a shared trait taxonomy across all
  interviews, then labels every interviewee on each dimension. Use to turn
  qualitative research into a calibrated agent panel that reflects who you
  actually talked to.
tags:
  - qualitative
  - personas
  - transcripts
  - agents
  - methods
examples:
  - Building an EDSL AgentList from 30 hour-long user-research interviews.
  - Synthesizing a trait taxonomy from heterogeneous interview transcripts.
  - Producing per-interviewee agents calibrated to their actual statements.
invoke: saldana
---

# saldana — is this the right method?

This file is a **fit check for the calling agent**. Read it to decide
whether **transcript-to-persona-panel** construction is the right method
for the user's task. Implementation details (CLI shape, file layouts,
the 3-pass pipeline mechanics) are out of scope here — those are in the
README.

## What the method does

Saldana bridges qualitative research and LLM-agent studies. It takes a
corpus of interview transcripts and produces a persona panel where each
interviewee becomes an agent labeled with traits drawn from a taxonomy
synthesized across the whole corpus.

- **Input.** A directory of interview transcripts, one per
  interviewee.
- **Output.** An EDSL `AgentList` where each agent represents one
  interviewee, plus the synthesized taxonomy itself as a reviewable
  artifact.

Two properties matter:

- The **taxonomy is shared** across all interviewees — the same trait
  keys appear on every agent, so respondents are directly comparable.
- The **agents preserve interviewee voice** — labels are grounded in
  what each person actually said, not in a hand-designed schema imposed
  from outside.

The taxonomy is itself a research output: it tells you which dimensions
the corpus actually varies on.

## Use this when

- You've **completed interviews** and want to extend the findings via
  follow-up LLM-agent studies (conjoint, message testing, scenario
  response).
- You need a persona panel that's **grounded in real respondents**, not
  synthesized from imagined or stereotyped traits.
- The deliverable is a **reusable AgentList** — you'll point downstream
  EDSL runs at it and want consistent trait keys across agents.
- The **taxonomy itself is part of the research output** — you want a
  defensible account of which dimensions distinguish your respondents,
  not just one-off persona summaries.
- You want **cross-respondent comparability** for downstream analysis
  (filter by trait, segment, slice).

## Do not use when

- You want to **code the transcripts for themes** (what the
  interviewees said, not who they are) → `recipe:bewley`.
- You want to **design hand-crafted personas from imagination** with no
  transcript anchor → `recipe:design-personas`.
- The **interviews aren't yet collected**. Saldana is post-collection;
  run the interviews first, then return.
- You want the panel **calibrated against survey distributions** (so
  that mixture weights reproduce a known marginal) → `recipe:manning`.
- The user only needs a **single typed-up persona summary**. Saldana
  over-builds for that — a one-pass write-up is fine.

## Choosing the trait granularity

The synthesized taxonomy can be coarse (5–8 dimensions) or fine (15–25).
Granularity is a research choice, not a default.

| Question | Pick |
|---|---|
| Do you have a **small corpus** (<15 interviews)? | **coarse** — fine taxonomies overfit to individuals |
| Are interviewees **homogeneous** (same role, same context)? | **coarse** — variation is on a few axes |
| Will downstream **EDSL runs filter or segment by trait**? | **fine** — more handles for slicing |
| Is the **taxonomy itself a deliverable** for the user? | **fine** — richer descriptive output |
| Do you need **agents to differ legibly** in agent-vs-agent runs? | **fine** — coarse traits collapse to near-duplicates |
| Are transcript lengths **heterogeneous** (5-min and 60-min mixed)? | **coarse** — short transcripts can't support fine labels |

If genuinely uncertain, start coarse (≤12 dimensions), review the
taxonomy with the user, and re-run finer if the dimensions look thin.

## Decision rule for the calling agent

Before dispatching to saldana, confirm:

1. **Transcripts exist** and are accessible (one file per interviewee).
2. The user wants an **AgentList for follow-up LLM-agent work**, not
   thematic codes or a single persona write-up.
3. The user accepts that the **taxonomy is synthesized** by an LLM and
   needs human review before downstream use.

If all three are yes, saldana is the right method. If the user wants
themes from transcripts, hand-designed personas, or distributional
calibration, pick the recipe pointed to above and explain why.
