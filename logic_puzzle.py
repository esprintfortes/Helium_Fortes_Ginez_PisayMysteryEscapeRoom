
from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def check_answer(self, user_answer):

        if self.get_status():
            print("Puzzle already solved!")
            return False

        if self.is_locked_out():
            print("Puzzle locked out!")
            return False

        try:
            user_answer = int(user_answer.strip())

        except ValueError:
            print("Invalid input! Please enter a number.")
            return False

        if self.is_correct(user_answer):
            self.mark_solved()
            print("Correct! Logic Console unlocked!")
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

    def check_answer(self, user_answer):

        if self.get_status():
            print("Puzzle already solved!")
            return False

        if self.is_locked_out():
            print("Puzzle locked out!")
            return False

        try:
            user_answer = int(user_answer.strip())

        except ValueError:
            print("Invalid input! Please enter a number.")
            return False

        if self.is_correct(user_answer):
            self.mark_solved()
            print("Correct! Logic Console unlocked!")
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

    def check_answer(self, user_answer):

        if self.get_status():
            print("Puzzle already solved!")
            return False

        if self.is_locked_out():
            print("Puzzle locked out!")
            return False

        try:
            user_answer = int(user_answer.strip())

        except ValueError:
            print("Invalid input! Please enter a number.")
            return False

        if self.is_correct(user_answer):
            self.mark_solved()
            print("Correct! Logic Console unlocked!")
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
