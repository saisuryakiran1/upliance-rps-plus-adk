# Rock–Paper–Scissors–Plus (ADK-style Agent)

This project implements a minimal AI Game Referee for Rock–Paper–Scissors–Plus
using Python and Google ADK principles.

## Overview
The chatbot acts as a referee between the user and the bot for a best-of-3 game.
It enforces rules, tracks state across turns, and ends the game automatically.

## State Model
- GameState persists:
  - Round number
  - User and bot scores
  - Bomb usage (once per player)
  - Game completion flag
- State is external to prompts and maintained across turns.

## Agent Design
- GameAgent orchestrates the interaction.
- User intent is processed by the agent.
- Explicit tools handle validation and state mutation.

## Tools
- tool_validate_move: Validates user input and enforces bomb constraints.
- tool_resolve_round: Determines round outcome and updates the game state.

## Architecture
- Intent understanding: handled in the agent.
- Game logic: isolated in tools.
- Response generation: handled after tool execution.
- Simple CLI-based conversational loop as required.

## Tradeoffs
- Bot strategy is intentionally simple to prioritize correctness and clarity.

## Future Improvements
- Smarter bot strategy
- Replay support
- Structured outputs

## How to Run
```bash
py main.py
