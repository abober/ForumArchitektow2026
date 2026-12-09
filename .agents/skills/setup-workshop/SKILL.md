---
name: setup-workshop
description: Identify the current workshop and interview its owner; initialize or adapt local context, work types, tools and boundaries on a first run or when moving hosts.
---

# Set up the workshop

1. Read the root [entry point](../../../AGENTS.md). If a profile exists, run status and read `knowledge/agreements.md`. Reuse recorded answers. When only the host changed, verify paths and capabilities before changing the profile.
2. Run `python3 tools/workshop.py init --name "Chosen name"` in the extracted folder if it has no profile. This creates a draft. If the host can edit files but has no terminal, use [manual operation](../../../docs/hosts.md#file-only-operation).
3. In a short interview ask about work actually done: role and preferred language, contexts and isolation, two recurring problems, where their sources of truth live, who owns decisions, approved data and access limits, and which host/tools are available. Ask one question at a time when the answer changes the next step. Offer the synthetic example for testing when the data boundary is unclear.
4. Save confirmed identity and data boundary in `workshop.json`; place longer agreements, approved source pointers and tool status in the corresponding knowledge registers. Create the first context and choose or write one work-type profile. A profile identifies trigger, inputs, rules, workflow, output path, review and done conditions. Record uncertain integration access as unknown.
5. Verify the root and scaffold. Summarize the result and set setup to active when the owner confirms the minimum scope, language, case type and data boundary. Defer optional integrations. Start the first case if included in the request.

No account, connector, download or deployment is implicit in setup. Test available command, runtime, and observed operation separately.
