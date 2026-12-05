---
name: anti-sycophancy-research
description: Use when fact-checking claims, verifying quotes or studies, or auditing personal, clinical, legal, or philosophical notes that need a cited Research file grounded in primary evidence.
---

# Anti-Sycophancy Research

Start one fresh-context research agent in the background on every invocation, including low-stakes lookups. When the agent tool offers `run_in_background`, set it to `true`. Give the agent the question and necessary facts. Copy Steps 1–4 into its task verbatim so it receives the instruction to launch its own dissenter. If a source skill is loaded, pass along the instructions and references the agent needs to follow its catalogue and guardrails in the fresh context.

The research agent executes Steps 1–4 in order and returns the framing, search log, evidence, citations, audit results, and unresolved access needs. All delegated agents return their work to their caller, including agents used for browser retrieval. The main agent waits for the research handoff, then writes the single Research file in Step 5. Only the Step 4 audit can be skipped for a low-stakes lookup.

## 1. Blind Framing & Competing Hypotheses

Before running any search, rewrite the query into a neutral third-person research question, stripping user stance, identity, and emotional framing cues. When critical factual context is missing, ask grounding questions through the main agent before searching. **Withhold preemptive citations and preferred conclusions** (preemptive citation framing strongly increases regressive sycophancy). Formulate three explicit targets before retrieval:

- **`H1`**: The proposed claim or interpretation.
- **`H0`**: The null or alternative explanation.
- **Steelman**: The strongest scholarly, clinical, or opposing case against `H1`.

*Completion criterion:* The neutral third-person question, `H1`, `H0`, and the opposing steelman are written before the first retrieval call.

## 2. Escalate the Primary-Source Ladder

Start with open scholarly APIs and canonical primary sources. Prefer scriptable retrieval over manual browsing whenever equivalent.

Escalate to full-text primary sources. If a source skill is loaded, follow its catalogue and guardrails. Try available full-text routes before falling back to abstracts. Log every query and database as you search, including the evidence for each confirmed gap.

*Completion criterion:* Every central claim is grounded in directly observed full text, or explicitly tagged `[abstract-verified]` or `[gap-confirmed]` alongside the exact queries and databases searched.

## 3. Mandatory Disconfirming & Replication Pass

For every anchor study, thinker, or doctrine supporting `H1`, execute a targeted *disconfirming pass*:

- Query works that cite the anchor for failed replications, errata/retractions, methodological critiques, and opposing meta-analyses.
- Record concrete study constraints: sample size (`N`), population scope (e.g., clinical vs. student/WEIRD cohort), design (cross-sectional/correlational vs. longitudinal/randomized), and missing control groups.
- Treat existing AI-generated notes in the repository as unverified hypotheses rather than primary evidence, and verify any persuasive citations inside them directly against raw full text.

*Completion criterion:* Every core claim carries at least one documented disconfirming search and an explicit boundary/null-result check.

## 4. Blind Single-Dissenter Audit (High-Stakes Topics)

When a query carries personal, relational, clinical, legal, or worldview stakes, the research agent launches **one fresh-context blind dissenter** and waits for its report. The research agent maps the returned findings to `H1` and `H0`, including evidence that supports `H1`. If a required launch fails, return the error. The main agent reports the block before writing a completed Research file.

Supply the dissenter *only* the anonymized third-person facts and retrieved primary sources. Withhold the user's thesis, journal prose, and conclusion. Instruct the dissenter to:

1. Deliver **concise, evidence-grounded dissent** that *steelmans* the opposing party or counter-interpretation.
2. Run a **perspective-flip** check: *"Would the same evidence yield the same verdict if the opposing party had framed the question?"*
3. Flag every leap from population-level or correlational findings to an individual behavioral conclusion. **Update each interpretation whenever directly observed primary full text supports it.**

*Completion criterion:* The research agent returns the audit findings or identifies the topic as a low-stakes factual lookup.

## 5. Write the Research File

The main agent writes exactly one cited Markdown Research file. Find an existing research note or a documented convention before choosing the path. Follow the repository's location and naming convention when present. Otherwise use `research/YYYY-MM-DD-<slug>.md`. Tell the user where you saved it.

Use exactly these six second-level Markdown headings in order. Put conclusions within each topic's (C) subsection.

1. **Framing** — the neutral third-person question, `H1`, `H0`, and the steelman against `H1`.
2. **Search log** — every query and database, with the evidence behind each `[gap-confirmed]`.
3. **Evidence by topic** — structure each topic as:
   - **(A) Directly Observed Primary Evidence** — brief verbatim quotes of at most 2–3 sentences each, exact statistics, and claim-level citations. Tag each atomic claim by observed depth (`[PMC-full-text]`, `[OA-full-text]`, `[library-full-text]`, `[book-primary]`, `[official-statute/code]`, `[abstract-verified]`, `[gap-confirmed]`).
   - **(B) Counter-Evidence, Replication Status & Methodological Limits** — null results, failed replications, sample/design limits, and verified absences of evidence.
   - **(C) Bounded Inference** — distinguish population data from individual inference, abstaining wherever primary evidence is missing.
4. **Dissenter audit** — what Step 4 found and how it affected the synthesis, or “low-stakes lookup, skipped”.
5. **Verification table** — each claim with its verification tag and a checked, working identifier such as a DOI, Gale `docId`, JSTOR stable ID, ASIN, or Internet Archive ID. For a gap without a known source identifier, link to its search-log evidence.
6. **Open items** — list each outstanding access need as `needs borrow`, `needs PDF`, or `needs browser`, with an identifier. Write “None” if there are no open items.

*Completion criterion:* The main agent verifies that the single Research file has exactly six second-level headings in order, all three subsections per topic, and a verification-table entry for every atomic claim with an accurate verification tag. For a high-stakes query, confirm the nested dissenter ran and the synthesis reflects the audit findings. Report the file path.
