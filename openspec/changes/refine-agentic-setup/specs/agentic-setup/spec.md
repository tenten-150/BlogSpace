## ADDED Requirements

### Requirement: Agent configuration documentation
The system SHALL document the agentic setup architecture in a capability spec at `openspec/specs/agentic-setup/spec.md`.

#### Scenario: Spec exists at correct location
- **WHEN** an agent looks for agentic setup documentation
- **THEN** the spec exists at `openspec/specs/agentic-setup/spec.md`

#### Scenario: Spec documents two-tier skill system
- **WHEN** an agent reads the agentic setup spec
- **THEN** it learns about `.agents/skills/` (community-sourced) and `.opencode/skills/` (OpenSpec workflow) directories

### Requirement: Config.yaml populated with project context
The `openspec/config.yaml` file SHALL contain project context including tech stack, conventions, and domain.

#### Scenario: Context section filled
- **WHEN** an agent reads `openspec/config.yaml`
- **THEN** it finds context describing Django, DRF, Python, and BlogSpace domain

#### Scenario: Rules section filled
- **WHEN** an agent reads `openspec/config.yaml`
- **THEN** it finds artifact-specific rules for proposal, design, specs, and tasks

### Requirement: AGENTS.md enhanced with testing expectations
The `AGENTS.md` file SHALL include clearer testing expectations and additional conventions.

#### Scenario: Testing expectations expanded
- **WHEN** an agent reads `AGENTS.md`
- **THEN** it finds specific testing frameworks, patterns, and coverage expectations

#### Scenario: Conventions section enhanced
- **WHEN** an agent reads `AGENTS.md`
- **THEN** it finds additional conventions for imports, error handling, and logging
