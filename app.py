from pathlib import Path
from wsgiref.simple_server import make_server

BASE_DIR = Path(__file__).resolve().parent
TEMPLATE = BASE_DIR / "templates" / "contacts.html"


def application(environ, start_response):
    method = environ["REQUEST_METHOD"]

    if method == "GET":
        with open(TEMPLATE, encoding="utf-8") as file:
            body = file.read().encode("utf-8")
        status = "200 OK"
    else:
        body = "Метод не поддерживается".encode()
        status = "405 Method Not Allowed"

    headers = [
        ("Content-Type", "text/html; charset=utf-8"),
        ("Content-Length", str(len(body))),
    ]
    start_response(status, headers)
    return [body]


if __name__ == "__main__":
    with make_server("", 8000, application) as server:
        print("Сервер запущен: http://127.0.0.1:8000")
        server.serve_forever()
