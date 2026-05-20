"""Example: Research workflow using the orchestrator."""

from src.orchestrator.agent import OrchestratorAgent
from src.skills.research_assistant import ResearchAssistant

def main():
    # Initialize orchestrator
    agent = OrchestratorAgent(
        primary_model="xiaomi/mimo-v2.5-pro"
    )
    
    # Register research skill
    agent.register_skill(ResearchAssistant())
    
    # Execute research task
    result = agent.execute(
        "Find recent papers on AI agent orchestration and summarize key findings"
    )
    
    print("Research Results:")
    print(result["summary"])

if __name__ == "__main__":
    main()
