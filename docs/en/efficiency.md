# Token, quota and time efficiency

> English translation of the [canonical Spanish guide](../../guias/eficiencia.md) at commit `2711120e997a27e24c86e9a25af3b689035d7501`. The Spanish source takes precedence if there is any discrepancy.

## 1. What to actually optimize

Input: instructions, submitted history, files and tool results. Output: responses and, depending on provider, reasoning. Calls, premium models, compute and storage may have separate quotas. Less visible text does not guarantee lower cost. Do not promise percentages without measuring.

| Avoid | Replace with |
|---|---|
| Pasting the entire previous conversation | Versioned project state + checkpoint |
| Reading every file before starting | Map, path names, symbol search, diff |
| Repeating long instructions | Short AGENTS.md + on-demand modules |
| Sending an entire log or huge JSON | specific error, summary, relevant lines and link |
| Querying all CI on every turn | Relevant run, commit, job and tests |
| Repeating a passing audit | Review changes since the audited commit and regressions |
| Asking about every minor decision | Clear scope and criteria; resolve reversible decisions |
| Generating many variants without criteria | One initial proposal, alternatives only if they add value |
| Auditing hundreds of items with AI | Scripts for format, hashes, duplicates, consistency; AI for ambiguous cases |
| Using the most expensive model for everything | Economical model for routine tasks; stronger reasoning for complex problems |

## 2. Minimal context and map

- Separate rules, requirements/architecture, mutable state and history. Use predictable paths, modules, IDs, headings, links and symbols. Consult only relevant sections; see [structure](handoff.md#project-files).
- If you cannot find a function: exact search by name/error, affected files and direct dependencies; expand progressively. When a terminal is available, read-only examples: `git status --short`, `git rev-parse HEAD`, `git diff --stat BASE...HEAD`, `git diff BASE...HEAD -- path`, `git log -5 --oneline`, `rg -n 'symbol' path`. Adapt BASE/HEAD to verified refs; do not assume main is always the base.
- Avoid dumping complete results into chat; use limits/pagination and relevant lines. If the first summary is insufficient, inspect the original data.

## 3. Work cycle

Follow the [AGENTS.md workflow](AGENTS.md). Group operations for the same objective on the same files, not unrelated objectives. For large batches: inventory of IDs, approved pattern, automated acceptance where appropriate and review of exceptions.

If a simpler alternative is already available, reuse it before expanding code or dependencies. For minimal-change practices, evidence-based instruction improvements and compression experiments, see [tools (Spanish)](../../guias/herramientas.md#herramientas-seleccionadas). Do not cut acceptance criteria or necessary tests.

## 4. Context recovery

- If the thread grows, create a small checkpoint in GitHub. Start another session only when history gets in the way or the tool recommends compaction; new conversations may also lose useful cache.
- Use native compaction if available. Do not manually inject hundreds of lines of history again.
- When switching model or agent: hand over branch, commit, PR, status, test and pending task. Never send credentials.
- The AI resuming work first verifies HEAD and does not repeat completed actions.

## 5. Quota control

Before/after large jobs, check the provider's actual indicator if available. Record date, tool/model, task, duration, visible starting/ending quota, result and cost if known. Do not confuse credits, tokens, server hours and requests. If the service provides no breakdown, record that instead of inventing figures.

Illustrative planning example: 60% development, 25% validation and 15% reserve. Adapt to the project and actual plan; it is neither a measurement nor an obligation.

- Prioritize lightweight models for extraction, documentation and scoped changes; use strong models/high reasoning selectively.
- Adjust context and output size to the objective when the interface allows it. A limit that is too low may truncate code or hide risks.
- Use context caching where available: stable instructions/prefixes and avoid unnecessarily rearranging large amounts of context.
- Classify access, network, quota, model or service failures. Apply the canonical rule of two failed corrections using the same approach; do not dismiss a new hypothesis backed by evidence.
- If quota runs out: save checkpoint, verify remote status and assign only the next task to another AI with authorized access. Do not buy credit or start a billable service without permission.
