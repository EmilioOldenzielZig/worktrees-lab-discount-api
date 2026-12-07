import json
from estimate.api import estimate
from estimate.cli import load
from estimate.render import to_text
items = load("examples/kitchen.json")
payload = json.load(open("examples/kitchen.json"))
mismatch = []
for d in range(101):
    api_total = estimate({**payload, "discount": d})["formatted"]["total"]
    cli_total = to_text(items, d).splitlines()[-1].split()[-2] + " EUR"
    if api_total != cli_total:
        mismatch.append((d, api_total, cli_total))
print(f"compared API vs CLI total for discount 0..100: {101 - len(mismatch)} equal, {len(mismatch)} different")
assert not mismatch, mismatch
