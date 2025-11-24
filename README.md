🤖 Multi-Functional Chatbot Utility
This is a simple command-line chatbot application written in Python that provides fixed conversational responses and integrates two utility functions: a basic arithmetic calculator and a two-player (User vs. Bot) game of Tic Tac Toe.
🚀 Getting Started
To run this project, you only need Python installed on your system.
Prerequisites
•	Python 3.x
Installation and Execution
1.	Save the provided code as a Python file (e.g., main.py).
2.	Open your command-line interface (CLI) or terminal.
3.	Navigate to the directory where you saved the file.
4.	Run the script using the following command:
Bash
python main.py
📋 Features and Commands
The chatbot operates in a main loop and accepts conversational input or special commands to switch modes.
Feature	Description	Command to Activate	Command to Exit
Conversational Chat	Handles basic greetings, goodbyes, and small talk using fixed, keyword-based responses.	(Default mode)	exit
Basic Calculator	Evaluates simple arithmetic expressions.	calculator	exit (in calculator mode)
Tic Tac Toe Game	Allows the user ('X') to play against the bot ('O') with win/draw detection.	tic tac toe	exit (in game mode)
Chatbot Commands
The main chatbot loop recognizes the following special commands:
•	exit: Terminates the entire application.
•	calculator: Enters the Calculator Mode.
•	tic tac toe: Starts a new Tic Tac Toe Game.
🧮 Calculator Mode
In Calculator Mode, the application uses Python's built-in eval() function to compute the result of mathematical expressions.
Example Interaction:
You: calculator
--- Calculator Mode (type 'exit' to go back) ---
Calc → (10 + 5) * 2
Result: 30
Calc → 10 / 0
Invalid expression. Try again.
Calc → exit
Returning to chatbot...
🎮 Tic Tac Toe Game
The user plays as 'X' and the bot plays as 'O'. Moves are input by specifying the row and column index (0 to 2), separated by a comma.
Example Interaction:
You: tic tac toe
--- Tic Tac Toe Game (You = X, Bot = O) ---
 |   | 
-----
 |   | 
-----
 |   | 
-----
Enter row,col (0-2) or 'exit' → 1,1
... (Game continues)
⚙️ Implementation Details
•	Intent Detection: Uses simple string matching (any(word in message)) against predefined keywords to determine the intent (detect_intent).
•	Responses: Fixed responses are stored in a dictionary and randomly selected using random.choice().
•	Game Logic: The Tic Tac Toe board is a list of lists. The bot's move is determined by a random selection of an available empty cell. Win checking is done by iterating through all possible row, column, and diagonal patterns.
📝 Future Enhancements
•	Advanced AI: Implement the Minimax algorithm for the Tic Tac Toe bot to make it unbeatable.
•	Robust Calculator: Replace the use of eval() with a safer, custom parsing function.
•	Data Externalization: Store the keywords and fixed responses in a separate configuration file (e.g., JSON) to simplify maintenance.
•	Better NLP: Integrate a lightweight NLP library (like NLTK) for more accurate intent matching beyond simple keyword presence.

