import math
import random
from state import State
from algorithms import minimax, alpha_beta


def get_human_move(game_state, player_name):
    while True:
        try:
            col = int(input(f"{player_name}, choose a column (0-6): "))
            if col < 0 or col > 6:
                print("Invalid column! Please choose between 0 and 6.")
                continue
            if col not in game_state.get_valid_locations():
                print("Column is full! Try another one.")
                continue
            return col
        except ValueError:
            print("Please enter a valid integer.")

def main():
    game_state = State()
    print("\n" + "="*25)
    print("   CONNECT 4 ACADEMY")
    print("="*25)
    print("1. Human vs Human")
    print("2. Human vs AI (Minimax)")
    print("3. Human vs AI (Alpha-Beta Pruning)")
    
    choice = input("\nSelect Mode: ")
    
    turn = 0 

    while True:
        game_state.display()
        
        if turn == 0:
            col = get_human_move(game_state, "Player 1")
            game_state.drop_piece(col, 1)
            
            if game_state.check_win(1):
                game_state.display()
                print("Congratulations! Player 1 wins! 😁")
                break
            turn = 1

        else:
            if choice == '1':
                col = get_human_move(game_state, "Player 2")
            elif choice == '2':
                print("AI is calculating move (Minimax)...")
                col, _ = minimax(game_state, 4, True)
            elif choice == '3':
                print("AI is calculating move (Alpha-Beta)...")
                col, _ = alpha_beta(game_state, 5, -math.inf, math.inf, True)
            else:
                print("Invalid choice. Defaulting to Human Player 2.")
                col = get_human_move(game_state, "Player 2")
            col, _ = alpha_beta(game_state, 4, -math.inf, math.inf, True)

            if col is None or col not in game_state.get_valid_locations():
                col = random.choice(game_state.get_valid_locations())

           

            game_state.drop_piece(col, 2)
            
            if game_state.check_win(2):
                game_state.display()
                winner = "Player 2" if choice == '1' else "The AI"
                print(f"Game Over! {winner} wins! ☺️")
                break
            turn = 0

    if not game_state.check_win(1) and not game_state.check_win(2):
        game_state.display()
        print("It's a Draw!")

if __name__ == "__main__":
    main()