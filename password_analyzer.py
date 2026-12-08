
import re
import string

class PasswordAnalyzer:

    def __init__(self, password):
        self.password = password
        self.score = 0
        self.feedback = []

    def analyze_length(self):
        if len(self.password) >= 12:
            self.score += 2
        elif len(self.password) >= 8:
            self.score += 1
        else:
            self.feedback.append("Use at least 8 characters.")

    def analyze_characters(self):
        if re.search(r"[A-Z]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add uppercase letters.")

        if re.search(r"[a-z]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add lowercase letters.")

        if re.search(r"\d", self.password):
            self.score += 1
        else:
            self.feedback.append("Add numbers.")

        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", self.password):
            self.score += 1
        else:
            self.feedback.append("Add special characters.")

    def check_strength(self):
        self.analyze_length()
        self.analyze_characters()

        if self.score >= 6:
            strength = "Strong"
        elif self.score >= 4:
            strength = "Medium"
        else:
            strength = "Weak"

        return strength

    def display_result(self):
        strength = self.check_strength()

        print("\n----- PASSWORD REPORT -----")
        print("Password Strength:", strength)
        print("Score:", self.score, "/ 6")

        if self.feedback:
            print("\nSuggestions:")
            for suggestion in self.feedback:
                print("-", suggestion)
        else:
            print("Excellent password!")

password = input("Enter password to analyze: ")

analyzer = PasswordAnalyzer(password)
analyzer.display_result()

