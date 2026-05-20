# API Reference

## OrchestratorAgent

### Methods

#### `__init__(primary_model, fallback_models)`
Initialize the orchestrator with model configuration.

#### `register_skill(skill)`
Register a new skill with the orchestrator.

#### `execute(task, context=None)`
Execute a task using the orchestrator.

## BaseSkill

### Methods

#### `__init__(name, description)`
Initialize a skill with name and description.

#### `execute(task, context=None)`
Execute the skill (must be implemented by subclasses).
