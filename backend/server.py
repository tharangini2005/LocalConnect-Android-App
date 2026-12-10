
from urllib.parse import urlparse
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

jobs = [
    {
        "id": 1,
        "title": "Junior Java Developer",
        "company": "Demo Tech Solutions",
        "city": "Tirupati",
        "category": "IT",
        "salary": "₹18,000–25,000 / month",
        "description": "Java, OOP and SQL. Freshers welcome."
    },
    {
        "id": 2,
        "title": "Customer Support Executive",
        "company": "Demo Services",
        "city": "Chittoor",
        "category": "Support",
        "salary": "₹12,000–18,000 / month",
        "description": "Telugu and English communication skills."
    },
    {
        "id": 3,
        "title": "Android Developer Intern",
        "company": "Demo Mobile Labs",
        "city": "Hyderabad",
        "category": "IT",
        "salary": "₹10,000–15,000 / month",
        "description": "Java, Android SDK and REST APIs."
    }
]


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        path = urlparse(self.path).path

        if path == "/":
            response = {
                "status": "success",
                "message": "LocalConnect API is running",
                "endpoint": "/jobs"
            }

        elif path == "/jobs":
            response = jobs

        else:
            self.send_error(404, "Endpoint not found")
            return

        data = json.dumps(
            response, ensure_ascii=False
        ).encode("utf-8")

        self.send_response(200)
        self.send_header(
            "Content-Type", "application/json; charset=utf-8"
        )
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":

    server = HTTPServer(("0.0.0.0", 8000), Handler)

    print("=" * 50)
    print("LocalConnect Backend Started Successfully")
    print("Server: http://localhost:8000")
    print("Jobs API: http://localhost:8000/jobs")
    print("=" * 50)

    server.serve_forever()
