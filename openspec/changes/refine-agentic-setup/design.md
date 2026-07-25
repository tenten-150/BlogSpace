## Context

BlogSpace has a two-tier agentic setup:
- `.agents/skills/` holds 5 community-sourced skills (code-review-expert, django-expert, django-patterns, receiving-code-review, refactor)
- `.opencode/skills/` holds 6 OpenSpec workflow skills (propose, apply, archive, explore, sync, update)
- `AGENTS.md` provides top-level agent instructions
- `openspec/` directory is scaffolded but empty (no specs, no archived changes)

The setup works but has gaps: no project-specific capability specs, empty config context, no testing skill, and no documentation of the setup architecture itself.

## Goals / Non-Goals

**Goals:**
- Populate `openspec/specs/` with capability specs for core features
- Fill `openspec/config.yaml` with project context and artifact rules
- Enhance `AGENTS.md` with clearer testing expectations
- Add a testing skill for Django test patterns
- Document the agentic setup architecture in a capability spec

**Non-Goals:**
- Changing the Django application code
- Adding MCP server configurations (out of scope for this change)
- Modifying existing community skills
- Restructuring the two-tier skill system

## Decisions

**Decision 1: Keep existing skill sources unchanged**
- Rationale: The 5 community skills are well-structured and sourced from reputable repos. Modifying them would create maintenance burden when upstream updates.
- Alternatives considered: Forking and customizing skills - rejected due to maintenance overhead.

**Decision 2: Add testing-patterns as a new skill rather than extending django-expert**
- Rationale: Testing is a distinct concern from general Django development. A separate skill allows focused testing guidance without bloating django-expert's 6,000+ lines.
- Alternatives considered: Adding testing sections to django-expert - rejected due to already large file size.

**Decision 3: Document agentic setup as an OpenSpec capability**
- Rationale: The setup architecture is complex enough to warrant formal documentation. This makes it easier for new contributors to understand and maintain.
- Alternatives considered: Adding to AGENTS.md only - rejected because AGENTS.md is for conventions, not architectural documentation.

**Decision 4: Fill config.yaml with minimal but useful context**
- Rationale: Overly detailed context wastes tokens. Focus on tech stack, conventions, and domain that agents need.
- Alternatives considered: Copying all AGENTS.md content into config.yaml - rejected due to redundancy.

## Risks / Trade-offs

- **Risk**: Adding specs may create maintenance burden if not kept in sync with code → **Mitigation**: Specs focus on behavioral requirements, not implementation details
- **Risk**: Testing skill may overlap with django-expert's testing references → **Mitigation**: Testing skill focuses on patterns and conventions, django-expert covers broader testing strategies
- **Risk**: Config.yaml context may become stale → **Mitigation**: Keep context minimal and focused on stable facts (tech stack, conventions)
