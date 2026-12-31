class Response:
    def __init__(self, body: str, status: str = "200 OK"):
        self.body = body
        self.status = status

    def to_bytes(self) -> bytes:
        data = self.body.encode("utf-8")
        head = (
            f"HTTP/1.1 {self.status}\r\n"
            "Content-Type: text/plain; charset=utf-8\r\n"
            f"Content-Length: {len(data)}\r\n"
            "Connection: close\r\n"
            "\r\n"
        )
        return head.encode("utf-8") + data
