# Multi-Modal AI Agent Orchestration System

A sophisticated AI agent orchestration platform that coordinates multiple specialized AI models to perform complex, multi-step tasks autonomously. Powered by **Xiaomi MiMo V2.5 Pro** as the primary reasoning engine.

## Features

- 🤖 **Agent Delegation System**: Spawns specialized sub-agents with isolated contexts
- 🎯 **Skill-Based Routing**: 93+ pre-built skills for different domains
- 🔄 **Multi-Model Integration**: Seamless switching between MiMo, Claude, GPT, DeepSeek
- 💾 **Persistent Memory**: Cross-session knowledge retention and retrieval
- ⏰ **Cron-Based Automation**: 24/7 scheduled tasks with intelligent alerting

## Architecture

```
┌─────────────────────────────────────────────────┐
│                  Orchestrator                    │
│              (Hermes Agent + MiMo)               │
└───────────────┬─────────────────┬───────────────┘
                │                 │
    ┌───────────▼───────────┐ ┌───▼───────────────┐
    │    Task Dispatcher    │ │  Memory Manager    │
    └───────────┬───────────┘ └───────────────────┘
                │
    ┌───────────▼───────────────────────────────────┐
    │              Skill Router                      │
    │  ┌─────────┐ ┌─────────┐ ┌─────────┐         │
    │  │ Crypto  │ │Research │ │Content  │  ...     │
    │  │ Skills  │ │ Skills  │ │ Skills  │         │
    │  └─────────┘ └─────────┘ └─────────┘         │
    └───────────────────────────────────────────────┘
                │
    ┌───────────▼───────────────────────────────────┐
    │              Model Pool                        │
    │  ┌─────────┐ ┌─────────┐ ┌─────────┐         │
    │  │  MiMo   │ │ Claude  │ │  GPT-4  │  ...    │
    │  │ V2.5 Pro│ │ Sonnet  │ │   o     │         │
    │  └─────────┘ └─────────┘ └─────────┘         │
    └───────────────────────────────────────────────┘
```

## Installation

```bash
# Clone repository
git clone https://github.com/namgeru-web/mimo-agent-orchestrator.git
cd mimo-agent-orchestrator

# Install dependencies
pip install -r requirements.txt

# Configure API keys
cp config.example.yaml config.yaml
# Edit config.yaml with your API keys
```

## Usage

```python
from src.orchestrator.agent import OrchestratorAgent
from src.skills.crypto_analyzer import CryptoAnalyzer

# Initialize orchestrator with MiMo
agent = OrchestratorAgent(
    primary_model="xiaomi/mimo-v2.5-pro",
    fallback_models=["claude-sonnet-4", "gpt-4o"]
)

# Register skills
agent.register_skill(CryptoAnalyzer())

# Execute task
result = agent.execute(
    "Analyze Solana meme tokens and identify top 3 opportunities"
)

print(result.summary)
```

## API Keys Required

- **Xiaomi MiMo**: Get from [platform.xiaomimimo.com](https://platform.xiaomimimo.com)
- **Anthropic Claude**: Get from [console.anthropic.com](https://console.anthropic.com)
- **OpenAI GPT**: Get from [platform.openai.com](https://platform.openai.com)

## Metrics

- **15+ active automated workflows**
- **50+ tasks completed daily**
- **93 specialized skills deployed**
- **Cross-platform integration** (Telegram, Discord, Web)

## License

MIT License - See [LICENSE](LICENSE) for details

## Contact

- **Email**: nrey951@gmail.com
- **GitHub**: [@namgeru-web](https://github.com/namgeru-web)
