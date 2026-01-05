import random
from state import GameState

# Tool: Validate move
def tool_validate_move(move: str, is_user: bool, state: GameState):
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return False, "Invalid move. This round is wasted."

    if move == "bomb":
        if is_user and state.user_bomb_used:
            return False, "You already used your bomb."
        if not is_user and state.bot_bomb_used:
            return False, "Bot already used its bomb."

    return True, "Valid move."


# Tool: Resolve round and mutate state
def tool_resolve_round(user_move: str, bot_move: str, state: GameState):
    # Track bomb usage
    if user_move == "bomb":
        state.user_bomb_used = True
    if bot_move == "bomb":
        state.bot_bomb_used = True

    # Decide outcome
    if user_move == bot_move:
        outcome = "Draw"
    elif user_move == "bomb":
        state.user_score += 1
        outcome = "User wins"
    elif bot_move == "bomb":
        state.bot_score += 1
        outcome = "Bot wins"
    else:
        beats = {
            "rock": "scissors",
            "scissors": "paper",
            "paper": "rock"
        }
        if beats[user_move] == bot_move:
            state.user_score += 1
            outcome = "User wins"
        else:
            state.bot_score += 1
            outcome = "Bot wins"

    state.round_number += 1
    if state.round_number > 3:
        state.game_over = True

    return outcome


def choose_bot_move(state: GameState):
    if not state.bot_bomb_used and random.random() < 0.2:
        return "bomb"
    return random.choice(["rock", "paper", "scissors"])
