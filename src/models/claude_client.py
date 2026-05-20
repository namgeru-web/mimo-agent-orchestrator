"""Anthropic Claude API client."""

class ClaudeClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.anthropic.com/v1"
    
    def chat_completion(self, messages, model="claude-sonnet-4"):
        """Send chat completion request to Claude."""
        # Implementation here
        return {"response": "Claude response"}
