
import os
import shutil
from pathlib import Path

class SmartFileOrganizer:

    def __init__(self, directory):
        self.directory = Path(directory)

        self.file_types = {
            "Images": [".jpg", ".jpeg", ".png", ".gif"],
            "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
            "Videos": [".mp4", ".mkv", ".avi"],
            "Music": [".mp3", ".wav"],
            "Archives": [".zip", ".rar", ".7z"],
            "Python": [".py"],
        }

    def get_category(self, extension):
        for category, extensions in self.file_types.items():
            if extension.lower() in extensions:
                return category

        return "Others"

    def organize(self):
        if not self.directory.is_dir():
            print("Invalid directory!")
            return

        moved = 0

        for file in self.directory.iterdir():

            if not file.is_file():
                continue

            category = self.get_category(file.suffix)

            folder = self.directory / category
            folder.mkdir(exist_ok=True)

            destination = folder / file.name

            if destination.exists():
                print(f"Skipped duplicate: {file.name}")
                continue

            try:
                shutil.move(str(file), str(destination))
                print(f"Moved: {file.name} -> {category}")
                moved += 1

            except OSError as error:
                print("Error:", error)

        print(f"\nOrganization completed!")
        print(f"Total files moved: {moved}")


if __name__ == "__main__":

    folder_path = input("Enter folder path: ")

    organizer = SmartFileOrganizer(folder_path)
    organizer.organize()

