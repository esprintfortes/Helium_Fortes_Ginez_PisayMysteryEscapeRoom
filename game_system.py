from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_answer = input("Enter your answer: ")
    if puzzle.check_answer(user_answer):
        print("Correct answer!")
    else:
        print("Incorrect answer.")

    attempts = puzzle.get_attempts()
    print("Incorrect attempts:", attempts)
    print("Remaining attempts:", 3 - attempts)

    if puzzle.is_locked_out():
        print("Warning: Security lock activated! Limit of 3 incorrect attempts reached.")

    def get_current_puzzle():
        for puzzle in escape_puzzles:
            if not puzzle.get_status():
                return puzzle
        return None
    
    def view_progress():
        print("\n===== PUZZLE PROGRESS =====")

        locked = False

        for i, puzzle in enumerate(escape_puzzles, start=1):

            if puzzle.get_status():
                status = "SOLVED"

            elif locked:
                status = "LOCKED"

            elif not puzzle.is_not_locked_out():
                status = "SECURITY LOCKED"
                locked = True

            else:
                status = "AVAILABLE"

            print(f"{i}. {puzzle.puzzle_name} - {status}")

    def view_attempts():
        print("\n===== INCORRECT ATTEMPTS =====")

        total_attempts = 0

        for puzzle in escape_puzzles:
            attempts = puzzle.get_attempts()
            print(f"{puzzle.puzzle_name}: {attempts}")
            total_attempts += attempts

        print("----------------------------")
        print(f"Total Incorrect Attempts: {total_attempts}")

    def solve_current_puzzle():
        current_puzzle = get_current_puzzle()