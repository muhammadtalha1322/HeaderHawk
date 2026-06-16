class ScoreEngine:
    def __init__(self, analysis_result):
        self.data = analysis_result
        self.score = 100
        self.issues = []

    def calculate(self):
        if not self.data.get("hsts"):
            self.score -= 25
            self.issues.append("Missing HSTS")

        if not self.data.get("csp"):
            self.score -= 25
            self.issues.append("Missing CSP")

        if not self.data.get("xframe"):
            self.score -= 15
            self.issues.append("Missing X-Frame-Options")

        if not self.data.get("xcontent"):
            self.score -= 15
            self.issues.append("Missing X-Content-Type-Options")

        if not self.data.get("referrer"):
            self.score -= 10
            self.issues.append("Missing Referrer Policy")

        if not self.data.get("permissions"):
            self.score -= 10
            self.issues.append("Missing Permissions Policy")

        return self.score

    def get_grade(self):
        if self.score >= 90:
            return "A"
        elif self.score >= 80:
            return "B"
        elif self.score >= 70:
            return "C"
        elif self.score >= 50:
            return "D"
        return "F"

    def report(self):
        return {
            "score": self.calculate(),
            "grade": self.get_grade(),
            "issues": self.issues
        }
