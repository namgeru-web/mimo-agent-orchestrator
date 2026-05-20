"""Example: Content creation pipeline."""

from src.orchestrator.agent import OrchestratorAgent
from src.skills.content_creator import ContentCreator

def main():
    # Initialize orchestrator
    agent = OrchestratorAgent(
        primary_model="xiaomi/mimo-v2.5-pro"
    )
    
    # Register content skill
    agent.register_skill(ContentCreator())
    
    # Execute content task
    result = agent.execute(
        "Create a technical blog post about AI agent orchestration"
    )
    
    print("Content Created:")
    print(result["content"])
    print(f"\nFormat: {result['format']}")

if __name__ == "__main__":
    main()
