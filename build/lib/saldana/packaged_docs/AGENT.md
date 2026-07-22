# Saldaña — Agent Operating Guide

## When to invoke

When the user has interview transcripts (`.docx`) and wants an EDSL
`AgentList` that reflects the interviewees on a consistent taxonomy.
Output is suitable as input to `recipe:run-with-llm-agents`.

## When NOT to use

- Personas are hand-designed (no transcripts) — use the hand-designed
  path in `recipe:design-personas`.
- Transcripts are not in `.docx` format. Convert them first; saldana
  reads `.docx` only.
- The user wants a single typed-up persona summary rather than a
  taxonomy-labeled AgentList. saldana over-builds for that use; ask
  the user.

## Operating sequence

1. **Verify transcripts.** They must be in `data/transcripts/*.docx`
   (or another directory passed via `--transcripts-dir`). One file
   per interviewee. Filenames become the agent IDs.

2. **Run the pipeline.**

   ```bash
   saldana run \
       --transcripts-dir data/transcripts/ \
       --out data/agents.yaml \
       --model claude-sonnet-4-7
   ```

   Three passes happen in sequence:
   - **Pass 1 (map):** per transcript, extract candidate trait
     dimensions and the value for that interviewee. Results land in
     a temporary file.
   - **Pass 2 (reduce):** synthesize a unified taxonomy from all
     candidate dimensions. Outputs `data/taxonomy.json` for review.
   - **Pass 3 (label):** re-pass each transcript and label the
     interviewee on every dimension in the unified taxonomy.

3. **Review the taxonomy** before finalizing the agent list. The
   reduce step's choice of dimensions shapes everything downstream.
   Ask the user whether to keep, merge, or drop dimensions.

4. **Output:** `data/agents.yaml` — an EDSL `AgentList` where each
   agent has `name = <transcript stem>` and `traits = {dimension:
   value, …}` on the shared taxonomy.

5. **Hand off to `recipe:run-with-llm-agents`** with the new agent
   list.

## Cost discipline

The pipeline runs ~3 LLM passes per transcript. For 30 transcripts
that's ~90 LLM calls. Always show the cost estimate before running
(`saldana run --estimate-cost-only` if available; otherwise compute
manually as `n_transcripts × 3 × per_call_cost`).

## Common pitfalls

- **Heterogeneous transcript lengths.** A 5-minute transcript has
  thinner data than a 60-minute one; the labels for the short one
  will be sparser. Document this in Limitations if it's substantial.
- **PII in transcripts.** Saldaña does not redact. If transcripts
  contain names, locations, or other PII, redact them upstream
  before running, or pass `--scrub-pii` if available.
- **Non-English transcripts.** The pipeline assumes English. For
  other languages, set the model accordingly and verify the taxonomy
  step's quality on a small sample first.

## Cross-references

- `recipe:design-personas` — the broader recipe; saldana is one of
  the three construction paths.
- `recipe:run-with-llm-agents` — downstream; consumes
  `data/agents.yaml`.
- `recipe:bewley` — qualitative coding of the *content* of the
  transcripts (different goal: theme identification, not persona
  construction).
- `library:methods/persona-calibration.md` — calibrating individual
  personas against ground truth, which the saldaña output is good
  candidate input for.
