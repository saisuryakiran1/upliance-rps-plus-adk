from agent import GameAgent

def explain_rules():
    print("Game Rules:")
    print("1. Best of 3 rounds")
    print("2. Moves: rock, paper, scissors, bomb")
    print("3. Bomb can be used once and beats everything")
    print("4. Invalid input wastes the round")
    print("5. Game ends automatically after 3 rounds\n")

def main():
    agent = GameAgent()
    explain_rules()

    while not agent.state.game_over:
        print(f"\nRound {agent.state.round_number}")
        user_move = input("Enter your move: ").strip().lower()
        response = agent.process_turn(user_move)
        print(response)

    print("\n=== GAME OVER ===")
    if agent.state.user_score > agent.state.bot_score:
        print("Final Result: YOU WIN 🎉")
    elif agent.state.bot_score > agent.state.user_score:
        print("Final Result: BOT WINS 🤖")
    else:
        print("Final Result: DRAW 🤝")

if __name__ == "__main__":
    main()
