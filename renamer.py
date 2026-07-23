import os


class FileRenamer:

    def __init__(self, folder):
        self.folder = folder

    def rename_files(self, prefix):

        if not os.path.exists(self.folder):
            print("Folder not found.")
            return

        files = os.listdir(self.folder)

        count = 1

        for file in files:

            old_path = os.path.join(self.folder, file)

            if os.path.isdir(old_path):
                continue

            extension = os.path.splitext(file)[1]

            new_name = f"{prefix}_{count}{extension}"

            new_path = os.path.join(self.folder, new_name)

            try:
                os.rename(old_path, new_path)
                print(f"{file} -> {new_name}")
                count += 1

            except Exception as e:
                print(f"Error: {e}")
