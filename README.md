# saldana — interview transcripts to calibrated AgentList persona panel
<!-- id: saldana/saldana -->

saldana converts interview transcripts into an EDSL AgentList by extracting narrative personas, synthesizing a shared trait taxonomy, and labeling each persona against that taxonomy. The agent helps the user choose transcripts, target trait granularity, model, and quality-control checks before handing off `agents.yaml`, `taxonomy.json`, and provenance logs to simulation or calibration workflows.

## When to use this
<!-- id: saldana/when-to-use -->

- The user has interview transcripts and wants simulated agents grounded in those interviews.
- The output should be an EDSL AgentList rather than a qualitative report.
- The agent population should share a common taxonomy so personas are comparable.
- The user needs traceable provenance from transcript to persona traits.

## When this is a stretch (and how to adapt)
<!-- id: saldana/when-stretch -->

- The transcripts are messy or uneven. Run a small subset first and review the taxonomy before processing everything.
- The user wants theme analysis more than reusable agents. Start with [bewley](#bewley/bewley), then return to saldana if personas are still needed.
- The user needs population shares matching an external benchmark. Use saldana to create candidate agents, then [manning](#manning/manning) to calibrate mixture weights.
- The material is not `.docx`. Convert to `.docx` or adapt the source into transcript text before running the pipeline.
- The transcripts contain sensitive information. Redact names and identifiers before persona extraction; the generated AgentList should not leak real identities.

## Decision rule for the calling agent
<!-- id: saldana/decision-rule -->

Before dispatching to saldana, confirm:

1. The source material consists of interview-style transcripts or similarly rich participant narratives.
2. The desired output is a panel of reusable simulated agents.
3. The user wants traits normalized across participants, not just one-off summaries.
4. The user can review taxonomy and persona quality before downstream use.

If yes to all four, saldana is the right method.

## Inputs and elicitation
<!-- id: saldana/inputs -->

### Transcript directory
<!-- id: saldana/inputs-transcripts -->

What it is: a directory of `.docx` transcripts, one per participant or interview unit.

How the agent elicits this:
- Ask where the transcript directory lives and roughly how many files it contains.
- Ask whether transcripts are anonymized and whether any files should be excluded.
- Ask whether transcripts are comparable in interview guide and population; mixed corpora can produce muddled taxonomies.

Default to suggest: run the first pass on a representative subset if there are many transcripts or quality is uncertain.

Fallback: if transcripts are not in `.docx`, convert them first or use [bewley](#bewley/bewley) to manage text until conversion is ready.

### Trait taxonomy size
<!-- id: saldana/inputs-taxonomy-size -->

What it is: the approximate number of dimensions used to describe personas consistently.

How the agent elicits this:
- Ask what downstream simulation needs to vary: role, context, goals, constraints, behavior, expertise, or attitudes.
- Keep the taxonomy small enough for agents to remain interpretable.
- Warn when a high dimension count is just mirroring idiosyncratic transcript details.

Default to suggest: about 8 dimensions for a moderate interview set.

Fallback: if the user is unsure, use the default and review `taxonomy.json` before accepting `agents.yaml`.

### Model and run mode
<!-- id: saldana/inputs-model -->

What it is: the LLM and pass/resume settings for the three-pass extraction pipeline.

How the agent elicits this:
- Ask whether the user wants a full run or a resumable staged run.
- Ask whether model cost, speed, or persona richness matters most.
- If a prior output directory exists, inspect it before rerunning from scratch.

Default to suggest: a full run with the package default model for normal transcript sets.

Fallback: resume from the last successful pass when an interrupted output directory already has pass artifacts.

## Outputs
<!-- id: saldana/outputs -->

The output directory contains:

- `taxonomy.json` — shared persona dimensions and allowed labels synthesized across transcripts.
- `agents.yaml` — EDSL AgentList-style persona panel for downstream studies.
- `saldana_log.json` — model, files, pass status, and provenance metadata.
- Intermediate pass artifacts — narrative personas, raw attributes, and taxonomy-labeled records useful for review and recovery.

## Workflow
<!-- id: saldana/workflow -->

Canonical sequence:

1. Review and anonymize transcripts.
2. Run `saldana run --input-dir <transcripts> --output-dir <personas>`.
3. Inspect intermediate persona narratives for identity leakage or hallucinated traits.
4. Review `taxonomy.json` for useful, comparable dimensions.
5. Inspect `agents.yaml` and spot-check several agents against source transcripts.
6. Use the AgentList in EDSL simulations or pass it to [manning](#manning/manning) for aggregate calibration.

## Worked examples
<!-- id: saldana/examples -->

### Building personas from customer interviews
<!-- id: saldana/example-customer-personas -->

User: "I have 24 customer interviews and want agents for a product simulation."

Agent: "Saldana is the right tool. First, are these `.docx` transcripts, and have names/company identifiers been removed? I’d use the default taxonomy size unless the simulation needs specific dimensions like buying authority, technical skill, or urgency."

User: "They are docx, anonymized. Buying authority and technical skill matter."

Agent: "I’ll include those as dimensions to look for during review, run the pipeline, then we’ll inspect the taxonomy before using the AgentList."

```bash
saldana run \
  --input-dir data/customer_transcripts \
  --output-dir .saldana/customer_personas \
  --target-dimensions 8
```

Output: an AgentList-style `agents.yaml`, taxonomy, and provenance log.

### Resuming an interrupted persona run
<!-- id: saldana/example-resume -->

```bash
saldana run \
  --resume .saldana/customer_personas \
  --output-dir .saldana/customer_personas
```

Output: remaining pipeline passes complete without discarding earlier artifacts.

## Quick command reference
<!-- id: saldana/commands -->

For full options, run `saldana run --help`.

| Command | Purpose |
|---|---|
| `saldana run` | Convert transcript `.docx` files into taxonomy-labeled personas and an AgentList output. |

## Common pitfalls
<!-- id: saldana/pitfalls -->

- A taxonomy synthesized from heterogeneous populations can blur important segments; split corpora when interview populations are fundamentally different.
- Persona richness can leak source identity if transcripts are not anonymized first.
- Treating the generated taxonomy as final without review leads to brittle downstream simulations.
- Very long transcripts may be truncated or summarized; spot-check high-value interviews.

## Cross-references
<!-- id: saldana/xrefs -->

- Upstream: [bewley](#bewley/bewley) can help cleanly inspect transcripts and identify themes before persona generation.
- Downstream: [manning](#manning/manning) calibrates persona mixture weights; [oneheart](#oneheart/oneheart) can use personas in multi-agent social simulations.
- Adjacent methods: [messick](#messick/messick) validates the behavior of studies that use the generated agents.
