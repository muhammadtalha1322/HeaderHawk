class HeaderAnalyzer:
    def __init__(self, headers):
        self.headers = headers

    def check_hsts(self):
        return "Strict-Transport-Security" in self.headers

    def check_csp(self):
        return "Content-Security-Policy" in self.headers

    def check_xframe(self):
        return "X-Frame-Options" in self.headers

    def check_xcontent(self):
        return "X-Content-Type-Options" in self.headers

    def check_referrer(self):
        return "Referrer-Policy" in self.headers

    def check_permissions(self):
        return "Permissions-Policy" in self.headers

    def analyze_cookies(self):
        cookies = self.headers.get("Set-Cookie", "")
        issues = []

        if cookies:
            if "Secure" not in cookies:
                issues.append("Missing Secure flag")
            if "HttpOnly" not in cookies:
                issues.append("Missing HttpOnly flag")
            if "SameSite" not in cookies:
                issues.append("Missing SameSite attribute")

        return issues

    def run_all_checks(self):
        return {
            "hsts": self.check_hsts(),
            "csp": self.check_csp(),
            "xframe": self.check_xframe(),
            "xcontent": self.check_xcontent(),
            "referrer": self.check_referrer(),
            "permissions": self.check_permissions(),
            "cookie_issues": self.analyze_cookies()
        }
