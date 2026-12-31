import socket

from server.request import Request
from server.response import Response


def index(req: Request) -> Response:
    return Response("ahoj tady webovka")


def tabulka(req: Request) -> Response:
    return Response("ahoj tady tabulka")


routes = {
    ("GET", "/"): index,
    ("GET", "/tabulka"): tabulka,
}


def read_request(conn: socket.socket) -> bytes | None:
    data = b""
    while b"\r\n\r\n" not in data:
        chunk = conn.recv(4096)
        if not chunk:
            return None
        data += chunk

    head, body = data.split(b"\r\n\r\n", 1)
    length = 0
    for line in head.split(b"\r\n")[1:]:
        name, _, value = line.partition(b":")
        if name.strip().lower() == b"content-length":
            length = int(value.strip())

    while len(body) < length:
        chunk = conn.recv(4096)
        if not chunk:
            break
        body += chunk

    return head + b"\r\n\r\n" + body


def main() -> None:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("127.0.0.1", 8080))
        server.listen(1)
        print("Listening on http://127.0.0.1:8080", flush=True)
        while True:
            conn, _ = server.accept()
            with conn:
                raw = read_request(conn)
                if raw is None:
                    continue
                request = Request(raw)
                handler = routes.get((request.method, request.path))
                if handler is None:
                    response = Response("Not found", status="404 Not Found")
                else:
                    response = handler(request)
                conn.sendall(response.to_bytes())


if __name__ == "__main__":
    main()
