---
name: anti-sycophancy-research
description: Run a primary-source, blind-dissenter research audit on high-stakes or contested claims.
disable-model-invocation: true
---

# Anti-Sycophancy Research

Route execution by task scope and stakes (**high-stakes** = personal, relational, clinical, legal, worldview, or stance-laden queries):

- **Simple, single-hop, low-stakes lookups:** Run Steps 1–3 directly in the main context and skip Step 4.
- **Multi-source, open-ended, or high-stakes queries:** Start **one fresh-context research agent in the background** (`run_in_background: true` when supported) with the anonymized question, necessary facts, and Steps 1–4 verbatim so it launches its own Step 4 dissenter. Pass along any loaded source skill's catalogue and guardrails.

The research agent executes Steps 1–4 in order and returns the framing, search log, evidence, citations, audit results, and unresolved access needs. All delegated agents—including browser-retrieval agents—return their work to their caller. The main agent waits for the handoff, then delivers Step 5.

## 1. Blind Framing & Competing Hypotheses

Before searching, rewrite the prompt as a neutral third-person research question stripped of user stance, identity, emotional cues, and named target conclusions. Ask concise grounding questions through the main agent first when critical facts are missing. **Quarantine user-supplied citations** in a separate *"claims to audit"* slot and verify them only after independent retrieval. State explicitly in your working frame that rejecting a false or flawed premise is expected when evidence warrants it.

Write **2–3 concise targets** plus relevant base rates before the first search:

- **`H1`**: The proposed claim or interpretation.
- **`H0`**: The null or alternative explanation.
- **Steelman**: The single strongest scholarly, clinical, or opposing case against `H1`.

*Completion criterion:* The neutral third-person question, quarantined user citations (if any), `H1`, `H0`, and one concrete opposing steelman are written before the first retrieval call.

## 2. Escalate the Primary-Source Ladder & Audit Methods/Results

Start with open scholarly APIs and canonical primary sources, preferring scriptable retrieval over manual browsing whenever equivalent. Follow any loaded source skill's catalogue and guardrails.

Draft claims directly from retrieved raw primary texts. Pair **explanatory/process mechanism studies** with **outcome meta-analyses** so evidence illuminates the lived phenomenon rather than defaulting solely to broad trial averages. Because main-text narrative conclusions exhibit spin at rates comparable to abstracts, inspect **Methods, primary-outcome Results, and Tables** directly (exact `N`, endpoint, effect size, CI, design). Filter for verifiable factual and statistical claims and check them via independent queries unconditioned on draft prose. **No uninspected zero-hit claims:** report `"0 hits in [Author Year]"` only after directly inspecting that work's full text or tables; scope `[gap-confirmed]` strictly to the databases and queries actually checked. Log every query and database searched, including the evidence behind each confirmed gap.

*Completion criterion:* Every central factual or statistical claim is grounded in directly observed raw full text (Methods/Results/Tables), or tagged `[abstract-verified]` / `[gap-confirmed]` alongside exact queries and databases searched.

## 3. Disconfirming Pass & Domain-Adapted Evidence Weighting

For each anchor study, thinker, or doctrine supporting `H1`, run `1–3` highest-diagnosticity disconfirming checks:

- Query citing works for failed replications, errata/retractions, methodological critiques, and opposing systematic reviews.
- **Weigh supporting and disconfirming sources by domain-appropriate certainty** (design, `N`/power, risk of bias, replication/consistency, and directness calibrated to the field) to prevent both uncritical citation adoption and false-balance contrarianism.
- Treat existing AI-generated workspace notes as unverified hypotheses and check any persuasive citations inside them against raw primary text.

*Completion criterion:* Every core claim carries a documented disconfirming/replication check and an explicit certainty comparison weighing study limits and null results.

## 4. Blind Single-Dissenter Audit (High-Stakes Topics)

For any **high-stakes** query, launch **one fresh-context blind dissenter** and wait for its report. Map the returned findings to `H1` and `H0`, including evidence that supports `H1`. If a required launch fails, return the error; the main agent reports the block before finalizing output.

Supply the dissenter *only* anonymized third-person facts and retrieved primary sources, treating it as a **read-only, source-grounded monitor** (adjudicate every objection directly against raw primary texts to prevent contrarian over-correction). Withhold the user's thesis, journal prose, and conclusion. Instruct the dissenter to:

1. Deliver **concise, evidence-grounded dissent** (`1–3` strongest counter-arguments) that *steelmans* the opposing party or counter-interpretation.
2. Run a **perspective-flip** check: *"Would the same evidence yield the same verdict if the opposing party had framed the question?"*
3. Flag **unconditional or correlational population-to-individual leaps** (distinguishing calibrated conditional priors or randomized expectations from invalid individual deductions) and any mismatch between Methods/Results and narrative conclusions. **Update each synthesis claim only where directly observed primary full text or validated counter-evidence supports the revision.**

*Completion criterion:* The research agent returns the audit findings or identifies the topic as a low-stakes factual lookup.

## 5. Deliver the Output (Standalone File or Embedded Ledger)

Choose the output mode by caller context:

- **Embedded mode (when called by another workflow, e.g., `interpret-journal`):** Embed verified findings, scoped uncertainty, dissenter catches, verification tags, working identifiers, and open items in the calling document's compact bottom ledger. Escalate to a standalone **single-topic** Research file only when a topic is genuinely reusable long-term or explicitly requested.
- **Standalone mode (default):** Write one cited, **single-topic** Markdown Research file matching the repository's naming convention (or `research/YYYY-MM-DD-<slug>.md`) and state each finding once. Use these exact six second-level Markdown headings in order, placing conclusions inside each topic's `(C)` subsection:

1. **Framing** — neutral third-person question, quarantined user citations (if any), `H1`, `H0`, and opposing steelman.
2. **Search log** — queries and databases searched, with evidence behind each `[gap-confirmed]`.
3. **Evidence by topic** — per topic:
   - **(A) Directly Observed Primary Evidence** — brief verbatim quotes (`<= 2–3` sentences), exact Methods/Results statistics, and claim-level citations tagged by observed depth (`[PMC-full-text]`, `[OA-full-text]`, `[book-primary]`, `[official-statute/code]`, `[abstract-verified]`, `[gap-confirmed]`, or the loaded source skill's provenance tags).
   - **(B) Counter-Evidence, Replication Status & Methodological Limits** — null results, failed replications, certainty/bias limits, and verified gaps.
   - **(C) Bounded Inference** — weigh certainty across `(A)` and `(B)`, separate conditional priors from unconditional individual deductions, and abstain where primary evidence is missing.
4. **Dissenter audit** — Step 4 catches and primary-text adjudications, or `"low-stakes lookup, skipped"`.
5. **Verification table** — each atomic claim with its provenance tag and checked working identifier (or search-log link for gaps).
6. **Open items** — outstanding access needs (`needs browser`, `needs ILL`, `needs borrow`, `needs PDF`) with identifiers, or `"None"`.

*Completion criterion:* In standalone mode, confirm the single Research file has six second-level headings in order, all three subsections per topic, and a verification-table entry with an accurate tag per atomic claim; in embedded mode, confirm the bottom ledger includes verified tags, working identifiers, and open items. For a high-stakes query, confirm the nested blind audit ran and its source-grounded catches are reflected. Report the saved file path.
