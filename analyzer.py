import re

class URLAnalyzer:
    def __init__(self, blacklist_file):
        self.blacklist_file = blacklist_file
        self.blacklist = self.load_blacklist()

    def load_blacklist(self):
        try:
            with open(self.blacklist_file, "r") as f:
                return [line.strip() for line in f if line.strip()]
        except FileNotFoundError:
            return []

    def analyze(self, url):
        results = {}

        # Keyword scan
        suspicious_keywords = ["secure login", "free prize", "bank verify", "password"]
        results["keyword"] = any(k.lower() in url.lower() for k in suspicious_keywords)

        # Blacklist check
        results["blacklist"] = any(b in url for b in self.blacklist)

        # SSL validation (mock: fails if not https)
        results["ssl"] = url.startswith("https://")

        return results
