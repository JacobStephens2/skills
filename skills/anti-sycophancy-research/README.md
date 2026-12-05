# anti-sycophancy-research

A five-step research protocol that runs retrieval and evidence checks in a fresh background agent and saves one cited Markdown Research file:

1. **Blind framing & competing hypotheses** (`H1`, `H0`, and an opposing steelman before any search).
2. **Primary-source escalation** (open scholarly APIs and canonical primary sources first, then other full-text routes before relying on abstracts).
3. **Mandatory disconfirming & replication pass** (citation graphs for failed replications, retractions, null results, and design/sample constraints).
4. **Blind single-dissenter audit** (one fresh-context subagent running a concise steelman + perspective-flip check).
5. **Epistemically partitioned output** (`(A)` directly observed extractive evidence with depth tags, `(B)` counter-evidence & limits, `(C)` bounded inference).

You can add your own source skill to the prompt to supply a catalogue and access guardrails.

High-stakes runs require two levels of delegation so the research agent can launch the dissenter. With Codex CLI's V1 agents, start the session with `codex -c agents.max_depth=2`. [Codex CLI depth setting](https://github.com/openai/codex/blob/rust-v0.174.0/codex-rs/core/src/config/mod.rs#L4378-L4382)
