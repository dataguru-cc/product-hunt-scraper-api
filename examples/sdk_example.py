"""Product Hunt scraper API: DataGuru Python SDK example.

Runs DataGuru's Product Hunt APIs and prints the JSON they return:
  - Product Hunt Leaderboard: $0.0012 per successful request ($1.20 per 1,000)
  - Product Hunt Product Launch & Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py producthunt-leaderboard
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def producthunt_leaderboard(dg):
    """Product Hunt Leaderboard: Scrape Product Hunt daily, yesterday, weekly, or monthly top product launches and leaderboards including rank, upvotes, comments, and topics."""
    return dg.call("producthunt-leaderboard")


def producthunt_product(dg):
    """Product Hunt Product Launch & Details: Scrape Product Hunt product launch details, tagline, makers, upvotes, daily rank, pricing, reviews, awards, categories, and similar products."""
    return dg.call(
        "producthunt-product",
        target="notion",
    )


EXAMPLES = {
    "producthunt-leaderboard": producthunt_leaderboard,
    "producthunt-product": producthunt_product,
}
DEFAULT = ['producthunt-leaderboard', 'producthunt-product']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
