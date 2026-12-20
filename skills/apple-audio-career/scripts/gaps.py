import csv
import json
import sys


def gaps(rows):
    result = {level: [] for level in ("gate", "required", "preferred")}
    for row in rows:
        name = row["requirement"].strip()
        level = row["priority"].strip()
        if not name or level not in result:
            raise ValueError("Invalid requirement or priority")
        if not row["evidence"].strip():
            result[level].append(name)
    return result


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8-sig", newline="") as stream:
        print(json.dumps(gaps(csv.DictReader(stream)), ensure_ascii=False))
