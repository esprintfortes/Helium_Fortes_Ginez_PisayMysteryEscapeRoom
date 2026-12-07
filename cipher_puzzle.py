
from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):

    
    def __init__(self):
        super().__init__("Cipher Terminal", "PISAY")
        
    
    def display_puzzle(self):
        print("\n===== CIPHER TERMINAL =====")
        print("\n Decode the encrypted message: ")
        print(" QJTBZ ")
        print("\n Hint: Move each letter one position ")
        print(" backward in the alphabet. ")

   
    def check_answer(self, user_answer):

        if self.get_status():
            print("Puzzle already solved!")
            return False

        if self.is_locked_out():
            print("Puzzle locked out!")
            return False

        user_answer = user_answer.strip().upper()

        if self.is_correct(user_answer):
            self.mark_solved()
            print("Correct! Cipher Terminal unlocked!")
            return True

        else:
            self.record_attempt()
            print("Incorrect answer!")

            if self.is_locked_out():
                print("You have used all three attempts.")
            else:
                print("Attempts remaining:",
                      3 - self.get_attempts())

            return False


