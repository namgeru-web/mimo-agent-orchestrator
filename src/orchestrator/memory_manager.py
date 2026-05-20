"""Memory manager for persistent cross-session knowledge."""

class MemoryManager:
    def __init__(self):
        self.short_term = {}
        self.long_term = {}
    
    def store(self, key, value, persistent=False):
        """Store a value in memory."""
        if persistent:
            self.long_term[key] = value
        else:
            self.short_term[key] = value
    
    def retrieve(self, key):
        """Retrieve a value from memory."""
        return self.short_term.get(key) or self.long_term.get(key)
    
    def clear_short_term(self):
        """Clear short-term memory."""
        self.short_term.clear()
