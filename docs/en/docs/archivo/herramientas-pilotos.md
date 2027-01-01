# Archive: installation and tool pilots

[Spanish source](../../../../docs/archivo/herramientas-pilotos.md) · Source revision: `d52c01a4b15b3dcd4043b638b993db34a32936cb`.

For occasional consultation; the current selection is in [tools](../../guias/herramientas.md). Consulted on 2026-12-27: check versions before using. None of this authorizes installation.

## Headroom: pilot, not permanent deployment

The project offers compression of structured text and tool results through a library, MCP or proxy. The greatest expected benefit is concentrated in repetitive data; publicly reported figures are measurements by its authors, not guarantees for this project or equivalent to subscription quotas.

First apply local filtering ([efficiency](../../efficiency.md)), then, if a relevant load remains, authorize a pilot with fictitious data and an identified version. Compare a control without compression and the same case with it: model, actual input/output, time, accuracy, detected errors and preserved evidence. Retain the original logs and access to omitted data; do not destructively compress a security diff, critical instruction or decisive tests. Disable if it omits evidence, increases consumption or compromises functionality. Do not redirect Claude/Codex credentials or real traffic to a proxy without authorization, enable billable APIs or evade provider limits. Do not assume a CLI integration works in the web application.

## What to install manually

In Claude Code, if the add-on is not already present, first install Setup from the official marketplace:

```text
/plugin install claude-code-setup@claude-plugins-official
```

Usage: ask “Recommend configuration improvements for this repository in read-only mode; do not apply any.” Verify that the tool does not modify files.

If a Task Observer pilot is chosen, first inspect the repository and its version; install the plugin only in the test project through the compatible Plugins/marketplaces interface, or in Claude Code CLI according to its documentation:

```text
/plugin marketplace add rebelytics/one-skill-to-rule-them-all
/plugin install task-observer@one-skill-to-rule-them-all
```

Reload plugins or open another session and verify their scope. Do not assume the web interface supports identical commands. For a cloud-only environment, use its test environment exclusively; do not run commands on the owner's computer without permission. If the function requires payments, new access or external storage, stop. Retain Security Guidance and any already useful plugins (e.g. Playwright for browser tests and frontend-design where appropriate), without repeating installs. Do not modify security controls or enable additional review models without authorization.

## Reserve for specific cases

- [Elephant-Goldfish](https://github.com/google/elephant-goldfish-model): independent review of complex architectural decisions, such as accounts and synchronization; do not duplicate ordinary handoffs. See [procedure](../../guias/opcional/arquitectura-diseno.md).
- [21st.dev MCP](https://github.com/21st-dev/claude-code-plugin): catalog of interface references and components; reserve for the approved graphics phase, free access only. See [procedure](../../guias/opcional/arquitectura-diseno.md).
- [Unslop](https://github.com/heydamir/unslop): possible focused visual review; preserve the approved design, do not enable billable generation.
- [Agent Reach](https://github.com/Panniantong/Agent-Reach): evaluate only if a monitoring project requires web/social sources inaccessible through existing methods, with privacy, permissions and terms verified.
- [OmniRoute](https://github.com/cheaper-inference/OmniRoute): deferred due to complexity, credentials, possible data redirection and variable costs. Do not connect accounts or replace models without consent; a free quota offer does not guarantee no expense.
- [ECC](https://github.com/affaan-m/ECC): selectively reuse audited ideas/skills, do not install the whole package or multiply hooks. AgentShield is a specific candidate for local audits.
