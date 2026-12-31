class Request:
    def __init__(self, raw: bytes):
        head, self.body = raw.split(b"\r\n\r\n", 1)
        lines = head.decode("utf-8").split("\r\n")
        self.method, self.uri, self.version = lines[0].split(" ", 2)
        self.path = self.uri.split("?", 1)[0]
        self.headers = {}
        for line in lines[1:]:
            name, value = line.split(":", 1)
            self.headers[name.strip().lower()] = value.strip()
