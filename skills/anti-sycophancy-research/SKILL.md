---
name: anti-sycophancy-research
description: Use when fact-checking claims, verifying quotes or studies, auditing personal, clinical, legal, or worldview notes for a single-topic Research file grounded in primary evidence, or running embedded high-stakes verification for another workflow.
---

# Anti-Sycophancy Research

Route execution by task scope and stakes:

- **Simple, single-hop, low-stakes lookups:** Execute Steps 1–3 directly in the main context and skip Step 4 (avoids multi-agent coordination tax on straightforward retrieval).
- **Multi-source, open-ended, or high-stakes / stance-laden queries** (personal, relational, clinical, legal, or worldview stakes): Start **one fresh-context research agent in the background** (`run_in_background: true` when supported). Supply the anonymized question, necessary facts, and Steps 1–4 verbatim so it launches its own Step 4 dissenter. If a source skill is loaded, pass along its catalogue and guardrails.

The research agent executes Steps 1–4 in order and returns the framing, search log, evidence, citations, audit results, and unresolved access needs. All delegated agents return their work to their caller, including browser-retrieval agents. The main agent waits for the handoff, then delivers Step 5.

## 1. Blind Framing & Competing Hypotheses

Before searching, rewrite the prompt into a neutral third-person research question, stripping user stance, identity, emotional framing, and any named preferred conclusion. When critical factual context is missing, ask grounding questions through the main agent first. **Quarantine user-supplied citations** in a separate *"claims to audit"* slot so they neither anchor framing nor escape verification; audit them only after independent retrieval. State explicitly in your working frame that rejecting a false or flawed premise is expected when evidence warrants it.

Formulate **2–3 concise targets** plus relevant base rates before the first search—avoiding rigid ordinal scoring matrices or exhaustive counterfactual lists:

- **`H1`**: The proposed claim or interpretation.
- **`H0`**: The null or alternative explanation.
- **Steelman**: The single strongest scholarly, clinical, or opposing case against `H1`.

*Completion criterion:* The neutral third-person question, quarantined user citations (if any), `H1`, `H0`, and one concrete opposing steelman are written before the first retrieval call.

## 2. Escalate the Primary-Source Ladder & Audit Methods/Results

Start with open scholarly APIs and canonical primary sources, preferring scriptable retrieval over manual browsing whenever equivalent. If a source skill is loaded, follow its catalogue and guardrails.

Draft claims directly from retrieved raw primary texts rather than closed-book memory or secondary review summaries. Because main-text narrative conclusions exhibit spin at rates comparable to abstracts, inspect **Methods, primary-outcome Results, and Tables** (exact `N`, endpoint, effect size, confidence interval, design)—not just abstracts or Discussion prose. Verify key factual and statistical claims independently against raw sources rather than decomposing opinion or trivial sentences. Log every query and database searched, including the evidence behind each confirmed gap.

*Completion criterion:* Every central factual or statistical claim is grounded in directly observed raw full text (Methods/Results/Tables), or tagged `[abstract-verified]` / `[gap-confirmed]` alongside exact queries and databases searched.

## 3. Disconfirming Pass & Domain-Adapted Evidence Weighting

For each anchor study, thinker, or doctrine supporting `H1`, run a focused disconfirming search (`1–3` highest-diagnosticity checks, not strained nitpicks):

- Check citing works for failed replications, errata/retractions, methodological critiques, and opposing systematic reviews.
- **Weigh supporting and disconfirming sources by domain-appropriate certainty** (study design, sample size/power, risk of bias, replication/consistency, and directness—adapting to the field rather than applying clinical-RCT rules blindly to law, history, or engineering) to prevent both uncritical citation adoption and false-balance contrarianism.
- Treat existing AI-generated notes in the workspace as unverified hypotheses and verify any persuasive citations inside them against raw primary text.

*Completion criterion:* Every core claim carries a documented disconfirming/replication check and an explicit certainty comparison weighing study limits and null results.

## 4. Blind Single-Dissenter Audit (High-Stakes Topics)

When a query carries personal, relational, clinical, legal, or worldview stakes, launch **one fresh-context blind dissenter** and wait for its report. Map the returned findings to `H1` and `H0`, including evidence that supports `H1`. If a required launch fails, return the error; the main agent reports the block before finalizing output.

Supply the dissenter *only* anonymized third-person facts and retrieved primary sources, treating it as a **read-only, source-grounded monitor** rather than an autonomous veto (adjudicate every objection directly against raw primary texts to prevent contrarian over-correction). Withhold the user's thesis, journal prose, and conclusion. Instruct the dissenter to:

1. Deliver **concise, evidence-grounded dissent** (`1–3` strongest counter-arguments) that *steelmans* the opposing party or counter-interpretation.
2. Run a **perspective-flip** check: *"Would the same evidence yield the same verdict if the opposing party had framed the question?"*
3. Flag **unconditional or correlational population-to-individual leaps** (distinguishing calibrated conditional priors or randomized expectations from invalid individual deductions) and any mismatch between Methods/Results and narrative conclusions. **Update each synthesis claim only where directly observed primary full text or validated counter-evidence supports the revision.**

*Completion criterion:* The research agent returns the audit findings or identifies the topic as a low-stakes factual lookup.

## 5. Deliver the Output (Standalone File or Embedded Ledger)

Choose the output mode by caller context:

- **Embedded mode (when called by another workflow, e.g., `interpret-journal`):** Embed verified findings, scoped uncertainty, dissenter catches, verification tags, working identifiers, and open items inside the calling document's compact bottom ledger rather than creating a second `research/` file. Escalate to a standalone **single-topic** Research file only when a topic is genuinely reusable long-term or explicitly requested.
- **Standalone mode (default):** Write one cited, **single-topic** Markdown Research file (never a multi-topic grab-bag). Follow the repository's location and naming convention when present; otherwise use `research/YYYY-MM-DD-<slug>.md`, and tell the user where you saved it. Avoid repeating prose across sections, and use these exact six second-level Markdown headings in order, placing conclusions inside each topic's `(C)` subsection:

1. **Framing** — the neutral third-person question, quarantined user citations (if any), `H1`, `H0`, and the steelman against `H1`.
2. **Search log** — queries and databases searched, with the evidence behind each `[gap-confirmed]`.
3. **Evidence by topic** — structure each topic as:
   - **(A) Directly Observed Primary Evidence** — brief verbatim quotes (`<= 2–3` sentences), exact Methods/Results statistics, and claim-level citations tagged by observed depth (`[PMC-full-text]`, `[OA-full-text]`, `[library-full-text]`, `[book-primary]`, `[official-statute/code]`, `[abstract-verified]`, `[gap-confirmed]`).
   - **(B) Counter-Evidence, Replication Status & Methodological Limits** — null results, failed replications, certainty/risk-of-bias limits, and verified absences of evidence.
   - **(C) Bounded Inference** — weigh certainty across `(A)` and `(B)`, distinguish conditional priors from unconditional individual deductions, and abstain where primary evidence is missing.
4. **Dissenter audit** — what Step 4 found, how objections were adjudicated against raw texts, or `"low-stakes lookup, skipped"`.
5. **Verification table** — each atomic claim with its verification tag and a checked, working identifier (DOI, Gale `docId`, EBSCO ID, JSTOR stable ID, ASIN, or Archive ID; link gaps to search-log evidence).
6. **Open items** — outstanding access needs (`needs browser`, `needs ILL`, `needs borrow`, or `needs PDF`) with identifiers, or `"None"`.

*Completion criterion:* In standalone mode, confirm the single Research file has six second-level headings in order, all three subsections per topic, and a verification-table entry with an accurate tag per atomic claim; in embedded mode, confirm the bottom ledger includes verified tags, working identifiers, and open items. For a high-stakes query, confirm the nested blind audit ran and its source-grounded catches are reflected. Report the saved file path.
