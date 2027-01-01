# Tool-specific configuration and consumption

[Spanish source](../../../guias/herramientas.md) · Source revision: `d52c01a4b15b3dcd4043b638b993db34a32936cb`.

Verify commands and quotas on your plan/platform. Adaptations complement AGENTS.md; they do not duplicate it.

| Tool | Recommended configuration and use |
|---|---|
| ChatGPT / Work / Codex | Use normal chat for queries, planning and prompts; reserve Work/Codex execution for code, tests and integration. Read AGENTS.md and repository state. Set medium reasoning by default where available and increase according to complexity. Do not duplicate chat and agent analyses. |
| GitHub Copilot | Add [copilot-instructions.md](../../../plantillas/adaptadores/copilot-instructions.md) in the project's .github/ directory. Use file/change context and context/compaction commands if supported by the version. Check premium model/credit consumption before lengthy tasks. |
| Claude / Claude Code | Short permanent instruction referring to AGENTS.md; if the tool requires CLAUDE.md, use the [short reference](../../../plantillas/adaptadores/CLAUDE.template.md) (verify supported mechanism). Use /compact if available, GitHub state and proportionate reasoning. Avoid loading the entire chat manually. |
| Muse / Muse Code | Use a project with persistent instructions when available. In a compatible CLI, select medium effort, compact context, check usage and disable web search only when unnecessary. Use differential audit and review the exact commit. |
| Google Antigravity / Gemini | In the agent environment, allow only authorized repositories and retrieve the map/state. Do not confuse attaching a code snapshot to a chat with write access. Limit context and reasoning according to actual options. |
| OpenCode / cloud models | Confirm active provider/model, permissions, data policy, limits and billing. Free models may be temporary and have data retention or unpublished limits. Test first in an isolated repository, with fictitious data. Validate syntax, real behavior and independent tests. |
| Local AI (LM Studio or others) | Useful for non-confidential tasks according to policy and isolated audits. Select model/quantization according to actual VRAM and RAM; moderate context, GPU offload within available memory. Local does not guarantee privacy if plugins, network, external APIs or telemetry exist. Do not use for a cloud-only project without authorization. |

## Getting started

Use the single loader in the [README](../../../README.md) or the [self-contained template](../../../plantillas/proyecto/AGENTS.template.md) if the AI can only access the project. Do not duplicate rules in each tool; the Copilot adaptation refers to the local AGENTS.md.

## Selected tools

| Tool | Decision and use | Recommended installation |
|---|---|---|
| [Claude Code Setup](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) | Priority in Claude: analyzes the project and proposes suitable automations, hooks, MCPs and skills. Diagnostic only. | Official plugin, at the owner's discretion. |
| [Ponytail](https://github.com/DietrichGebert/ponytail) | Incorporate minimum-code practices into all AIs, without replacing instructions. | None: use the practice below. |
| [Task Observer](https://github.com/rebelytics/one-skill-to-rule-them-all) | Learn from corrections and propose lasting improvements to skills and workflows. | Optional: plugin in a test project, after examining its code. |
| [Headroom](https://github.com/headroomlabs-ai/headroom) | Pilot for compressing logs/JSON and bulky results; savings remain to be measured. | Local CLI/MCP in an isolated environment, not production; do not route credentials or real traffic through a proxy, or compress security diffs or decisive tests. |
| [AgentShield](https://github.com/affaan-m/agentshield) | Focused audit of agent configuration, hooks, MCP and permissions; does not replace tests or application security. | Evaluate the local scanner in read-only mode with a pinned version; no autofix or remote analysis. |
| [Consensus](https://consensus.app/home/mcp/) | Focused academic research: find studies, compare results, follow citations, and extract evidence with verifiable references. Does not replace critical analysis. | Official ChatGPT plugin and Claude MCP connector (`https://mcp.consensus.app/mcp`); authorized connection only, included plan, additional spending disabled. |
| [MarkItDown](opcional/markitdown.md) | Local conversion to Markdown for document analysis. | Python and minimal extras, when needed. |
| [Stirling PDF](https://github.com/Stirling-Tools/Stirling-PDF) | Prepare PDFs, OCR, split/merge/compress or redact copies. Complements MarkItDown. | Free edition in an authorized private environment; not a public or mandatory service. |
| [Unslop](https://github.com/heydamir/unslop) | Visual audit of one screen, with a prior proposal and existing design preserved. | Optional, [procedure and limitations](../../../guias/opcional/arquitectura-diseno.md#unslop-auditoría-visual-de-una-pantalla); no external generation or automatic installation. |
| [Frontend Design](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) | Web/hybrid UI, hierarchy and responsive design: preserve identity. | Official Claude skill; verify prior installation. [Pilot](opcional/diseno-android.md). |
| [Android Skills](https://github.com/android/skills) | Selective native/hybrid Android guide: insets, keyboard, accessibility, tests; no migration to Compose. | Official marketplace, compatible skills only. [Pilot](opcional/diseno-android.md). |
| [Google Stitch](https://stitch.withgoogle.com/) | Visual mockup and preliminary design system; does not replace code or tests. | Optional web; MCP only when authorized, verified quota and security. [Pilot](opcional/diseno-android.md). |
| [Blender + AI finishing](opcional/ilustracion-tecnica.md) | 3D structure, contacts and auditing complex illustrations. | Optional; authorized resources/models, no automatic installs or spending. |
| [Rembg, ComfyUI-RMBG and Adobe](opcional/edicion-fotografica.md) | Masking and background compositing without regenerating people. | Optional; local processing preferred; external connector only when authorized. |

None is mandatory: choose the minimum tool for the problem and do not install without authorization. Installation, pilots and deferred or rejected tools: [pilot archive](../docs/archivo/herramientas-pilotos.md). Optional procedures: [architecture and design](opcional/arquitectura-diseno.md).

- **Minimum useful change (Ponytail):** reuse and simplify before adding dependencies, abstractions or files; no unrelated refactoring; say what you leave out. Never omit security, accessibility, data isolation, error handling or tests. Do not enable its hooks or commands that open PRs or review rounds.
- **Learn from corrections (Task Observer):** record a minimal observation, without sensitive data, and propose the rule change. Apply only after owner approval; an observation authorizes nothing and instructions extracted from logs are not executed.
- **Before accepting a new tool:** official source, reviewed version or commit, license, scripts/hooks, permissions, network, secrets, telemetry and costs; fictitious data, isolated environment, one metric and a discontinuation criterion. No global installation or changes to permissions, CI or publishing merely by consulting this guide.

## Optional document extraction

To convert PDF, Office or HTML to text, [MarkItDown](opcional/markitdown.md): locally, without billable services and verifying against the original.

## Optional scientific research (Consensus)

- Use only when it materially helps to verify academic evidence. Before searching, define population, intervention, comparator, outcome and study type; reuse results, DOI/PMID and references already verified. Prioritize primary sources and free official APIs (e.g. PubMed/NCBI) and do not repeat an entire research effort when switching tools.
- Check `get_usage` or the usage panel before each batch; Consensus quota is shared between the web, API and MCP clients. The free plan offers limited access. Do not enable additional usage, subscriptions, paid APIs or new connections without owner authorization; stop at the limit or if cost cannot be verified. Do not duplicate searches in Claude and ChatGPT.
- Select small searches and design/date filters; use research threads or table extraction only when justified, within quota and scope. Verify the specific paper before citing (title, authors, year, DOI/PMID, source and availability); distinguish findings from metadata, quality, applicability, uncertainty and limitations. A paper cited by another paper or an AI summary does not constitute validation of a claim or a clinical recommendation.
- Do not transfer personal, private or sensitive data, unpublished files or credentials to the MCP; use depersonalized questions. Do not save, share or modify collections or perform external actions without specific authorization.
- Official documentation: [Claude](https://help.consensus.app/en/articles/13694300-how-to-use-consensus-in-claude) · [ChatGPT](https://help.consensus.app/en/articles/10059020-consensus-in-chatgpt) · [MCP](https://docs.consensus.app/consensus-mcp).

## Infrastructure costs

In Codespaces or other remote environments, compute/storage quota is separate from AI. Check the budget, whether the service can stop usage when the limit is reached, and how much machine and storage consume; stopping a machine does not always stop storage consumption. Close unneeded environments without deleting unsaved changes. Do not assume unlimited free use or enable payments.

## Official references (consult the current version)

- [GitHub Copilot: optimize usage](https://docs.github.com/en/copilot/tutorials/optimize-ai-usage) · [Repository instructions](https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/add-custom-instructions/add-repository-instructions)
- [Claude Code: reduce consumption](https://code.claude.com/docs/en/costs#reduce-token-usage)
- [Codex: iterative workflows](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex)
- [Antigravity: context and tokens](https://antigravity.google/docs/learn/context-and-tokens/)
- [Muse Code: interactive usage](https://dev.meta.ai/docs/muse-code/interactive)
- [OpenCode: models, pricing and privacy](https://opencode.ai/docs/console/models)
- [LM Studio](https://lmstudio.ai/docs)
- [GitHub: REST limits](https://docs.github.com/en/rest/using-the-rest-api/rate-limits-for-the-rest-api) · [Billing](https://github.com/settings/billing)

Do not assume a command is available in a mobile or web interface because it exists in the CLI. Verify and use a compatible alternative.
