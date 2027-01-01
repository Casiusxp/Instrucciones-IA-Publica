# Web and document queries: mandatory resource optimization

[Spanish source](../../../guias/consultas-web.md) · Source revision: `d52c01a4b15b3dcd4043b638b993db34a32936cb`.

Complements [AGENTS.md](../AGENTS.md), without expanding permissions or superseding project requirements. Objective: maximum accuracy, coverage, safety and performance with the minimum reasonable expenditure of credits, tokens, quota, compute, time and money.

## 1. Proactive discovery

In every query or task, especially when blocked or facing a complex task, evaluate whether a plugin/connector, browser extension, GitHub repository, open library, official API, MCP, automation tool or native function can materially improve the result. If one exists, tell the user without waiting for them to ask. Describe concrete usefulness, official link, actual availability and compatibility, maintenance/license, limits, privacy, permissions, safety and cost as applicable. Do not delay a simple answer, repeat unchanged recommendations or install by default. Prefer already connected and free tools. Consult [tool selection and configuration](herramientas.md) only as necessary.

## 2. Selecting the lowest-cost sufficient approach

| Operation | First choice | Justified escalation |
|---|---|---|
| Official bulletins and data | Official API, HTML/XML/RSS, direct download | Native search to find the source; specialized web extraction |
| General search | Native search and primary sources | Free TinyFish if available and sufficient; Firecrawl for difficulties |
| Web page extraction | Direct access, HTML/JSON and deterministic parsing | Free TinyFish if verified; Firecrawl reserved for complex pages or structured extraction |
| Selectors, forms and dynamic portals | Authorized browser; Chrome with ChatGPT extension if available | Interactive TinyFish, checking cost; Firecrawl if appropriate |
| PDF and name searches | Download once, native reader, PDF.js/PyMuPDF/pdftotext in authorized environment | Local OCR (e.g. Tesseract) for scanned pages; external service only as an authorized last resort |
| Word, Excel and CSV | Native tools, local processing (python-docx, openpyxl, Python) | [MarkItDown](opcional/markitdown.md) when beneficial |
| Repositories, data and comparisons | GitHub connector, own code, history and scripts | Justified additional tools |
| Research and diagrams | Official sources; Consensus when appropriate; Lucid or native diagram functions | Another service only if it adds value |

Do not assume a service available in ChatGPT works in another AI, automation, Worker, CI or API. Check actual execution, authorized environment and costs; local means the authorized execution environment, not necessarily the user's physical computer. Maintain a cloud-only workflow when required.

## 3. External credits

- Firecrawl ([official pricing](https://www.firecrawl.dev/pricing)): reserve for complex, dynamic or structured web extraction and sources that cannot be accessed through sufficient free methods. Avoid PDFs, already downloaded documents, searches resolved by native search, duplicates and repeat extraction of still-current results. Check balance/cycle and method pricing before batches with material consumption; measure actual receipts. Do not set a universal quota or presume PDFs are free.
- TinyFish ([official site](https://www.tinyfish.ai/)): prioritize verified free features for web search/extraction; use dynamic navigation and interaction only if beneficial and within authorized limits. Check terms and balance of the specific add-on: commercial API, plan, promotion and connector do not necessarily share the same quotas. Do not enable billable agents, monitors or flows by default.
- Provider credits, AI tokens/quota, API calls, compute minutes and storage are independent. If known, record: before/after balance, period, operation, verified consumption and cost; if there is no measurement, distinguish estimates from confirmed consumption.
- Subscribing, topping up, enabling automatic top-ups, buying credits, enabling APIs or integrating services that generate additional charges is prohibited without explicit authorization. Included credits must also be optimized; stop or change approach if it cannot be verified that usage is within budget. Do not evade limits or share secrets.

## 4. Documents and data

Download once per version, preserve the original, official URL, date, page reference, hash or identifier when useful. Search variants and normalize text using code; do not conclude a match is absent if pages, tables or text are missing. OCR only pages that need it; visually verify doubts and retain context. Reuse validated extraction if the version does not change; in monitoring, check freshness rather than treating an old copy as current. Avoid sending documents or personal information to external providers without authorization. Consult the [document guide](opcional/markitdown.md).

## 5. Tokens and execution

Apply [efficiency](../efficiency.md): minimal context, one concrete task, diffs before scanning repositories, focused tests, reuse CI and results from the same code and environment if still valid. Group necessary queries where possible; deduplicate by identifiers/hashes; use deterministic code for repetitive tasks and AI for ambiguity. Change method when it fails, do not repeat identical attempts; respect AGENTS.md limits and expand only based on evidence. Save a brief checkpoint to resume pending work.

## 6. Control and communication

Do not cut sources, accuracy, freshness, safety, validation, coverage or mandatory safeguards for savings. Distinguish accessible sources, partial review, complete verification, verified absence of publication and actual failure. Verify evidence, links, dates and results; do not invent consumption, searches, results or tests. Report actual coverage, tools used, useful alternatives, limitations, verifiable costs and pending items. For production or automations, first conduct an isolated pilot with acceptance criteria, bounded cost and a test of availability in the target environment; keep the existing engine until validation and authorization to integrate. Do not change code, dependencies, CI, deployments or automations merely by consulting this guide.
