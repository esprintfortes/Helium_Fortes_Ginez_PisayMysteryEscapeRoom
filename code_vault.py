from escape_puzzle import EscapePuzzle

class CodeVault(EscapePuzzle):
    def __init__(self):
        super().__init__("Final Security Lock", 5152)

    def display_puzzle(self):
        print("=== Final Security Lock ===")
        print("Combine these clues:")
        print("1. Number of letters in the decoded message from Puzzle 1.")
        print("2. Original security code from Puzzle 2.")
        print("3. Number of puzzles before this vault.")

    def check_answer(self, user_answer):
        if self.get_status():
            print("Puzzle already solved!")
            return False

        if self.is_locked_out():
            print("Puzzle is locked out!")
            return False

        user_answer = user_answer.strip()

        if len(user_answer) != 4 or not user_answer.isdigit():
            self.record_attempt()
             
        elif self.is_correct(int(user_answer)):
            self.mark_solved()
            return True
        else:
            self.record_attempt()

        if self.is_locked_out():
                print("You have used all three attempts.")
        else:
                print("Attempts remaining:", 3 - self.get_attempts())

        return False





