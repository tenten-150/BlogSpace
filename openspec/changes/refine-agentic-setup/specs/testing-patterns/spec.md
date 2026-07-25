## ADDED Requirements

### Requirement: Testing skill available
The system SHALL provide a testing-patterns skill in `.agents/skills/testing-patterns/SKILL.md`.

#### Scenario: Skill file exists
- **WHEN** an agent looks for testing guidance
- **THEN** the skill exists at `.agents/skills/testing-patterns/SKILL.md`

#### Scenario: Skill covers Django test patterns
- **WHEN** an agent reads the testing skill
- **THEN** it finds guidance on TestCase vs TransactionTestCase, factories, fixtures, mocking, and coverage

### Requirement: Testing conventions documented
The system SHALL document testing conventions in the testing skill.

#### Scenario: Factory patterns documented
- **WHEN** an agent needs to create test data
- **THEN** the skill provides factory patterns using factory_boy

#### Scenario: Test isolation patterns documented
- **WHEN** an agent writes tests
- **THEN** the skill provides guidance on test isolation, database transactions, and cleanup

### Requirement: Testing skill registered in lockfile
The `skills-lock.json` file SHALL include an entry for the testing-patterns skill.

#### Scenario: Lockfile updated
- **WHEN** a new skill is added
- **THEN** `skills-lock.json` contains an entry with source, sourceType, skillPath, and computedHash
