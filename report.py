class RiskReport:
    def __init__(self, url, results):
        self.url = url
        self.results = results

    def generate_text(self):
        text = f"Analysis Results for: {self.url}\n\n"

        # Keyword Scan
        if self.results["keyword"]:
            text += "✅ Keyword Scan: Suspicious phrase detected\n"
        else:
            text += "✅ Keyword Scan: No suspicious keywords\n"

        # Blacklist Check
        if self.results["blacklist"]:
            text += "❌ Blacklist Check: Domain flagged as malicious\n"
        else:
            text += "✅ Blacklist Check: Domain not found in blacklist\n"

        # Domain Validation
        if self.results["ssl"]:
            text += "✅ Domain Validation: SSL Certificate Valid\n"
        else:
            text += "❌ Domain Validation: Failed SSL Certificate\n"

        # Risk Level
        risk_level = self.calculate_risk()
        text += f"\nFINAL RISK LEVEL: {risk_level}\n"
        return text

    def calculate_risk(self):
        score = 0
        if self.results["keyword"]:
            score += 1
        if self.results["blacklist"]:
            score += 2
        if not self.results["ssl"]:
            score += 1

        if score >= 3:
            return "HIGH RISK"
        elif score == 2:
            return "MEDIUM RISK"
        else:
            return "LOW RISK"
