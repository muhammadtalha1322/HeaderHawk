import requests
import socket
from urllib.parse import urlparse


class Scanner:
    def __init__(self, url, timeout=10):
        self.url = url
        self.timeout = timeout
        self.response = None
        self.headers = {}
        self.ip = None

    def resolve_ip(self):
        try:
            domain = urlparse(self.url).netloc
            self.ip = socket.gethostbyname(domain)
        except Exception:
            self.ip = "Unknown"

        return self.ip

    def send_request(self):
        try:
            self.response = requests.get(
                self.url,
                timeout=self.timeout,
                allow_redirects=True,
                headers={"User-Agent": "HeaderHawk/1.0"}
            )
            self.headers = dict(self.response.headers)
            return self.response

        except requests.exceptions.RequestException as e:
            self.response = None
            self.headers = {}
            return str(e)

    def get_status_code(self):
        if self.response:
            return self.response.status_code
        return None

    def get_server(self):
        return self.headers.get("Server", "Unknown")

    def get_all_data(self):
        return {
            "url": self.url,
            "ip": self.resolve_ip(),
            "status_code": self.get_status_code(),
            "server": self.get_server(),
            "headers": self.headers
        }
