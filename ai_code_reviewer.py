
import ast
from pathlib import Path


class CodeReviewer:

    def __init__(self, file_path):
        self.file_path = Path(file_path)
        self.issues = []

    def load_code(self):
        try:
            return self.file_path.read_text(encoding="utf-8")
        except FileNotFoundError:
            print("Error: Python file not found!")
            return None

    def analyze_code(self, code):

        try:
            tree = ast.parse(code)
        except SyntaxError as error:
            self.issues.append(
                f"Syntax Error at line {error.lineno}: {error.msg}"
            )
            return

        for node in ast.walk(tree):

            # Detect unused-looking variables
            if isinstance(node, ast.Assign):

                for target in node.targets:

                    if isinstance(target, ast.Name):
                        if target.id.startswith("temp_"):
                            self.issues.append(
                                f"Review temporary variable: {target.id}"
                            )

            # Detect functions without documentation
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):

                if ast.get_docstring(node) is None:
                    self.issues.append(
                        f"Missing docstring: {node.name}"
                    )

            # Detect bare exception handling
            if isinstance(node, ast.ExceptHandler):

                if node.type is None:
                    self.issues.append(
                        f"Bare except block at line {node.lineno}"
                    )

    def generate_report(self):

        code = self.load_code()

        if code is None:
            return

        self.analyze_code(code)

        print("\n===== CODE REVIEW REPORT =====")

        print("File:", self.file_path.name)

        if self.issues:

            for number, issue in enumerate(
                self.issues, start=1
            ):
                print(f"{number}. {issue}")

        else:
            print("No issues detected by basic checks!")

        print("\nTotal findings:", len(self.issues))


if __name__ == "__main__":

    file_path = input("Enter Python file path: ")

    reviewer = CodeReviewer(file_path)

    reviewer.generate_report()

