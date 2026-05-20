"""Example: Crypto analysis using the orchestrator."""

from src.orchestrator.agent import OrchestratorAgent
from src.skills.crypto_analyzer import CryptoAnalyzer

def main():
    # Initialize orchestrator
    agent = OrchestratorAgent(
        primary_model="xiaomi/mimo-v2.5-pro"
    )
    
    # Register crypto skill
    agent.register_skill(CryptoAnalyzer())
    
    # Execute analysis task
    result = agent.execute(
        "Analyze top 5 Solana meme tokens and provide trading recommendations"
    )
    
    print("Crypto Analysis:")
    print(result["analysis"])
    print("\nRecommendations:")
    for rec in result["recommendations"]:
        print(f"- {rec}")

if __name__ == "__main__":
    main()
