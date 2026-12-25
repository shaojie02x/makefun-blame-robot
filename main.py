import json
from pathlib import Path


def main():
    entry = json.loads((Path(__file__).parent / "entry.json").read_text(encoding="utf-8"))
    print(entry["answer"])


if __name__ == "__main__":
    main()





