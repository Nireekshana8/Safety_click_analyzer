import os

class FileHandler:
    def __init__(self, filepath):
        self.filepath = filepath
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        if not os.path.exists(filepath):
            open(filepath, "w").close()

    def append(self, url):
        with open(self.filepath, "a") as f:
            f.write(url + "\n")

    def read_last(self, count=5):
        with open(self.filepath, "r") as f:
            lines = f.readlines()
        return [line.strip() for line in lines[-count:]]
