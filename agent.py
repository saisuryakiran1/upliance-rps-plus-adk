from tools import tool_validate_move, tool_resolve_round, choose_bot_move
from state import GameState

class GameAgent:
    def __init__(self):
        self.state = GameState()

    def process_turn(self, user_move: str):
        valid, message = tool_validate_move(user_move, True, self.state)

        if not valid:
            self.state.round_number += 1
            if self.state.round_number > 3:
                self.state.game_over = True
            return message

        bot_move = choose_bot_move(self.state)
        result = tool_resolve_round(user_move, bot_move, self.state)

        return (
            f"You played {user_move}, Bot played {bot_move}. "
            f"Round result: {result}. "
            f"Score → You: {self.state.user_score} | Bot: {self.state.bot_score}"
        )
