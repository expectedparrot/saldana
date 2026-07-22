# Saldaña

Convert interview transcripts into a labeled persona panel for follow-up LLM-agent studies. Synthesizes a shared trait taxonomy across all interviews, then labels every interviewee on each dimension. Use to turn qualitative research into a calibrated agent panel that reflects who you actually talked to.

Named for Johnny Saldaña, whose *Coding Manual for Qualitative
Researchers* is the canonical reference for translating interview text
into structured codes.

## Why a 3-pass pipeline (and not a single LLM call)

A naive "convert this transcript to a persona" prompt produces
inconsistent persona schemas — one transcript yields traits like
`risk_tolerance` and `industry_segment`; the next yields
`appetite_for_risk` and `vertical`. Without consistency, an
`AgentList` built this way is unusable for cross-respondent
comparison.

Saldaña fixes this with three passes:

1. **Map.** Per transcript, extract candidate trait dimensions
   (open vocabulary) and the value for that interviewee.
2. **Reduce.** Synthesize a single unified taxonomy across all
   candidate dimensions — merging synonyms, dropping
   one-off-only dimensions, naming the canonical form.
3. **Label.** Re-pass each transcript and label the interviewee on
   *every* dimension in the unified taxonomy. Missing dimensions
   become explicit "(not discussed)" labels rather than absent keys.

Result: every agent in the output `AgentList` has the same trait
keys, so they're directly comparable.

## Installation

```bash
pip install -e /path/to/capabilities/packages/saldana
```

Requires `python-docx` for transcript reading; this is a declared
dependency.

## Inputs

- A directory of `.docx` transcripts (one per interviewee).
  Filenames (without extension) become the agent `name`s.
- A model selection — defaults to claude-sonnet, configurable.

## CLI usage

```bash
saldana run \
    --transcripts-dir data/transcripts/ \
    --out data/agents.yaml \
    --model claude-sonnet-4-7
```

Other useful flags:

- `--taxonomy-out data/taxonomy.json` — save the reduced taxonomy
  for review (default: print to stdout after reduce step).
- `--max-traits N` — cap the unified taxonomy at N dimensions
  (default: 12; more produces sparser labels per agent).
- `--language LANG` — language hint for the LLM (default: English).

Run `saldana run --help` for the full flag list.

## Outputs

| File | Contents |
|---|---|
| `data/taxonomy.json` | The unified taxonomy from the reduce step. Review this before approving the run. |
| `data/agents.yaml` | The final `AgentList` (input-shape; YAML, per the inputs-vs-outputs persistence rule). |
| `data/saldana_log.json` | Per-transcript map and label outputs, for provenance. |

## Quality control

After running, before treating the agent list as authoritative:

1. **Open `data/taxonomy.json`.** Are the dimensions sensible? Are
   there obvious merges that should have happened (e.g., `age` and
   `years_old` both kept)? Is anything missing that the user
   expects?
2. **Open `data/agents.yaml`.** Spot-check 3–5 agents against their
   source transcripts. Are the labels accurate? Are the
   "(not discussed)" labels actually for things not discussed, or
   things the LLM missed?
3. **Run `messick validate tier1`** on a downstream EDSL run that
   uses this AgentList — this is the smoke test for whether the
   panel produces sensible responses.

## Cost

3 LLM passes per transcript. For N transcripts:

- Map: N calls (one per transcript)
- Reduce: 1 call (taxonomy synthesis)
- Label: N calls (one per transcript)

Total ≈ 2N + 1. With Anthropic claude-sonnet at typical transcript
lengths (~10K tokens per pass), expect ~$0.05–$0.10 per
transcript. Show estimate before running.

## Common pitfalls

- **Heterogeneous transcript lengths.** A 5-minute transcript yields
  thinner data than a 60-minute one; labels for the short one will
  be sparser. Document in Limitations if substantial.
- **PII in transcripts.** Saldaña does not redact. Redact upstream
  before running, or pass `--scrub-pii` if available.
- **Non-English transcripts.** Pipeline assumes English. For other
  languages, set `--language` and verify on a small sample first.
- **Treating the taxonomy as ground truth.** It's a synthesized
  artifact — the LLM made choices about which dimensions matter. The
  user should review it before downstream use.

## Cross-references

- `recipe:design-personas` — the broader recipe; saldaña is one of
  three construction paths (alongside hand-designed and
  CSV/DataFrame).
- `recipe:run-with-llm-agents` — downstream consumer of
  `data/agents.yaml`.
- `recipe:bewley` — qualitative coding of transcript *content* (what
  the interviewees said), not persona construction.
- `recipe:manning` — for calibrating mixture weights over the
  saldaña-built panel against an empirical target.
- `library:methods/persona-calibration.md` — individual persona
  calibration; saldaña output is good input.

## License

Same as the rest of the EP capabilities packages.
