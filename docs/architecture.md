# System Architecture

## Overview

The Multi-Modal AI Agent Orchestration System is designed to coordinate multiple AI models for complex task execution.

## Components

### Orchestrator Agent
The main controller that manages task decomposition and routing.

### Task Dispatcher
Routes tasks to appropriate skill handlers based on task type.

### Memory Manager
Manages persistent and short-term memory across sessions.

### Skill Router
Routes tasks to specialized skills based on domain expertise.

### Model Pool
Manages connections to multiple AI models (MiMo, Claude, GPT).

## Data Flow

1. User submits task
2. Orchestrator decomposes task into subtasks
3. Task dispatcher routes subtasks to appropriate skills
4. Skills execute using selected models
5. Results are synthesized and returned to user
