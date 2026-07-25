## Why

The BlogSpace agentic setup has a solid foundation but several gaps reduce its effectiveness: OpenSpec specs directory is empty (no capability documentation), `config.yaml` context/rules are placeholder-empty, and no MCP server is configured despite django-expert referencing one. These gaps mean agents lack project-specific context and the spec-driven workflow cannot be fully utilized.

## What Changes

- Populate `openspec/specs/` with capability specs for BlogSpace's core features
- Fill in `openspec/config.yaml` with project context (tech stack, conventions, domain) and artifact rules
- Enhance `AGENTS.md` with clearer testing expectations and additional conventions
- Add missing testing skill to `.agents/skills/` for Django test patterns
- Document the agentic setup architecture in a new capability spec

## Capabilities

### New Capabilities

- `agentic-setup`: Documentation of the agent configuration, skills, and workflow system
- `testing-patterns`: Skill and spec for Django testing conventions (factories, fixtures, coverage)

### Modified Capabilities

<!-- No existing specs to modify -->

## Impact

- Documentation files: `AGENTS.md`, `openspec/config.yaml`, `openspec/specs/`
- Configuration: `skills-lock.json` (if new skills added)
- New files: `.agents/skills/testing-patterns/`, `openspec/specs/agentic-setup/spec.md`, `openspec/specs/testing-patterns/spec.md`
- No code changes to the Django application itself
