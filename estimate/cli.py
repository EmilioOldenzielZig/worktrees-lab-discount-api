import argparse
import json

from .pricing import LineItem
from .render import to_text


def load(path: str) -> list[LineItem]:
    with open(path, encoding="utf-8") as f:
        return [LineItem(**row) for row in json.load(f)["items"]]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="estimate", description="Print a renovation estimate.")
    parser.add_argument("file", help="JSON file with line items")
    parser.add_argument("--discount", type=int, default=0, help="whole percentage discount (0-100)")
    args = parser.parse_args(argv)

    try:
        print(to_text(load(args.file), args.discount))
    except ValueError as e:
        parser.error(str(e))
    return 0
