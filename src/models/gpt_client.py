"""OpenAI GPT API client."""

class GPTClient:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openai.com/v1"
    
    def chat_completion(self, messages, model="gpt-4o"):
        """Send chat completion request to GPT."""
        # Implementation here
        return {"response": "GPT response"}
