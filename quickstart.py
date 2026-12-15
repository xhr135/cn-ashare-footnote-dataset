import json
from collections import Counter
from pathlib import Path

path = Path("sample_data/sample_27_leaders_gold.jsonl")
mods = Counter()
companies = set()
with path.open("r", encoding="utf-8") as f:
    for line in f:
        r = json.loads(line)
        mods[r["module"]] += 1
        companies.add((r["stock_code"], r["company_name"]))

print(f"Loaded {len(companies)} flagship companies | Module counts:")
for m, c in mods.most_common():
    print(f"  - {m}: {c} gold-verified footnote blocks")
