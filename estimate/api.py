"""A tiny JSON API and web page for the estimate. Standard library only.

Run it with ``python3 -m estimate.api`` and open http://127.0.0.1:8000/.
"""

import argparse
import json
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .pricing import LineItem, discount_cents, subtotal_cents, total_cents, vat_cents
from .render import euros

MAX_BODY_BYTES = 64 * 1024
INDEX_HTML = (Path(__file__).parent / "static" / "index.html").read_bytes()
ITEM_FIELDS = {"description": str, "quantity": int, "unit_price_cents": int}


def _whole_number(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _parse_item(row: object, index: int) -> LineItem:
    if not isinstance(row, dict) or set(row) != set(ITEM_FIELDS):
        raise ValueError(f"item {index} must have exactly: {', '.join(ITEM_FIELDS)}")
    if not isinstance(row["description"], str):
        raise ValueError(f"item {index}: description must be text")
    for field in ("quantity", "unit_price_cents"):
        if not _whole_number(row[field]) or row[field] < 0:
            raise ValueError(f"item {index}: {field} must be a whole number of 0 or more")
    return LineItem(**row)


def estimate(payload: object) -> dict:
    """Validate a request body and return the estimate. Raises ValueError on bad input."""
    if not isinstance(payload, dict) or not isinstance(payload.get("items"), list):
        raise ValueError("body must be an object with an 'items' list")
    items = [_parse_item(row, i) for i, row in enumerate(payload["items"])]
    discount = payload.get("discount", 0)
    if not _whole_number(discount):
        raise ValueError("discount must be a whole percentage")
    discount = max(0, min(100, discount))

    net = subtotal_cents(items)
    off = discount_cents(net, discount)
    vat = vat_cents(net - off)
    total = total_cents(items, discount=discount)
    return {
        "subtotal_cents": net,
        "discount_percent": discount,
        "discount_cents": off,
        "vat_cents": vat,
        "total_cents": total,
        "formatted": {"subtotal": euros(net), "discount": euros(off), "vat": euros(vat), "total": euros(total)},
    }


class Handler(BaseHTTPRequestHandler):
    def _send(self, status: HTTPStatus, body: bytes, content_type: str) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status: HTTPStatus, data: dict) -> None:
        self._send(status, json.dumps(data).encode(), "application/json")

    def do_GET(self) -> None:
        if self.path == "/":
            self._send(HTTPStatus.OK, INDEX_HTML, "text/html; charset=utf-8")
        else:
            self._json(HTTPStatus.NOT_FOUND, {"error": "not found"})

    def do_POST(self) -> None:
        if self.path != "/api/estimate":
            self._json(HTTPStatus.NOT_FOUND, {"error": "not found"})
            return
        length = self.headers.get("Content-Length", "0")
        if not length.isdigit():
            self._json(HTTPStatus.BAD_REQUEST, {"error": "invalid Content-Length"})
            return
        length = int(length)
        if length > MAX_BODY_BYTES:
            self._json(HTTPStatus.REQUEST_ENTITY_TOO_LARGE, {"error": "body too large"})
            return
        try:
            result = estimate(json.loads(self.rfile.read(length) or b"null"))
        except json.JSONDecodeError:
            self._json(HTTPStatus.BAD_REQUEST, {"error": "body is not valid JSON"})
        except ValueError as e:
            self._json(HTTPStatus.BAD_REQUEST, {"error": str(e)})
        else:
            self._json(HTTPStatus.OK, result)


def make_server(host: str = "127.0.0.1", port: int = 8000) -> ThreadingHTTPServer:
    return ThreadingHTTPServer((host, port), Handler)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="estimate.api", description="Serve the estimate API and web page.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args(argv)
    with make_server(args.host, args.port) as server:
        print(f"Serving on http://{args.host}:{server.server_address[1]}/", flush=True)
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
