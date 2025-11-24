import random

# -------------------- FIXED RESPONSE CHATBOT --------------------

responses = {
    "greeting": [
        "Hello! How can I help you?",
        "Hi there!",
        "Hey! What’s up?"
    ],
    "goodbye": [
        "Goodbye! Take care.",
        "See you soon!",
        "Bye!"
    ],
    "thanks": [
        "You're welcome!",
        "Happy to help!",
        "Anytime!"
    ],
    "how_are_you": [
        "I'm just code, but I'm doing great!",
        "Feeling awesome!",
        "All good here. You?"
    ],
    "default": [
        "Sorry, I didn't understand that.",
        "Can you rephrase that?",
        "Not sure what you mean."
    ]
}

keywords = {
    "greeting": ["hello", "hi", "hey"],
    "goodbye": ["bye", "goodbye", "see you"],
    "thanks": ["thanks", "thank you"],
    "how_are_you": ["how are you", "how r u", "how's it going"]
}


def detect_intent(message):
    message = message.lower()
    for intent, words in keywords.items():
        if any(word in message for word in words):
            return intent
    return "default"


# -------------------- BASIC CALCULATOR --------------------

def calculator():
    print("\n--- Calculator Mode (type 'exit' to go back) ---")

    while True:
        expression = input("Calc → ")

        if expression.lower() == "exit":
            print("Returning to chatbot...\n")
            break

        try:
            result = eval(expression)
            print("Result:", result)
        except:
            print("Invalid expression. Try again.")


# -------------------- TIC TAC TOE GAME --------------------

def print_board(board):
    for row in board:
        print(" | ".join(row))
        print("-" * 5)


def check_winner(board, player):
    win_patterns = [
        # rows
        board[0], board[1], board[2],
        # columns
        [board[0][0], board[1][0], board[2][0]],
        [board[0][1], board[1][1], board[2][1]],
        [board[0][2], board[1][2], board[2][2]],
        # diagonals
        [board[0][0], board[1][1], board[2][2]],
        [board[0][2], board[1][1], board[2][0]]
    ]
    return [player, player, player] in win_patterns


def tic_tac_toe():
    print("\n--- Tic Tac Toe Game (You = X, Bot = O) ---")
    board = [[" " for _ in range(3)] for _ in range(3)]

    def empty_cells():
        return [(i, j) for i in range(3) for j in range(3) if board[i][j] == " "]

    while True:
        print_board(board)

        # user's move
        try:
            move = input("Enter row,col (0-2) or 'exit' → ")
            if move == "exit":
                print("Returning to chatbot...\n")
                break

            r, c = map(int, move.split(","))
            if board[r][c] != " ":
                print("Cell occupied. Try another.")
                continue
            board[r][c] = "X"
        except:
            print("Invalid input. Use row,col format.")
            continue

        # check user win
        if check_winner(board, "X"):
            print_board(board)
            print("🎉 You win!")
            break

        # bot move
        cells = empty_cells()
        if not cells:
            print_board(board)
            print("It's a draw!")
            break

        br, bc = random.choice(cells)
        board[br][bc] = "O"

        # check bot win
        if check_winner(board, "O"):
            print_board(board)
            print("Bot wins! 😄")
            break


# -------------------- MAIN CHATBOT LOOP --------------------

def chatbot():
    print("Chatbot: Hello! Type 'exit' to quit.")
    print("Type 'calculator' for calculator or 'tic tac toe' to play the game.\n")

    while True:
        user = input("You: ").lower()

        if user == "exit":
            print("Chatbot: Bye!")
            break

        # special commands
        if "calculator" in user:
            calculator()
            continue

        if "tic tac toe" in user:
            tic_tac_toe()
            continue

        # normal chatbot response
        intent = detect_intent(user)
        reply = random.choice(responses[intent])
        print("Chatbot:", reply)


if __name__ == "__main__":
    chatbot()
