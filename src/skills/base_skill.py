"""Base class for all skills."""

class BaseSkill:
    def __init__(self, name, description):
        self.name = name
        self.description = description
    
    def execute(self, task, context=None):
        """Execute the skill."""
        raise NotImplementedError("Subclasses must implement execute()")
