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

            current_puzzle = get_current_puzzle()

            for i, puzzle in enumerate(escape_puzzles, start=1):

                if puzzle.get_status():
                    status = "SOLVED"

                elif puzzle == current_puzzle:
                    if puzzle.is_not_locked_out():
                        status = "AVAILABLE"
                    else:
                        status = "SECURITY LOCKED"

                else:
                    status = "LOCKED"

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
        puzzle = get_current_puzzle()
        if puzzle is None:
             print("Congratulations! You have escaped the escape room.")
             return

        if puzzle.is_locked_out():
            print("The puzzle is locked out due to 3 incorrect attempts.")
            return

        result = run_puzzle(puzzle)

        if result: 
            next_puzzle = get_current_puzzle()

            if next_puzzle is not None:
                print("You may proceed to the next puzzle.")
            else:
                print("Congratulations! You have escaped the escape room.")

        else: 
            print("Incorrect answer. You may now return to the menu.")

