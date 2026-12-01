import json
import sqlite3
from contextlib import closing
from pathlib import Path

ROOT=Path(__file__).resolve().parent

def run_sample():
    case=json.loads((ROOT/"样例.json").read_text(encoding="utf-8"))
    with closing(sqlite3.connect(":memory:")) as database:
        database.executescript((ROOT/"样例.sql").read_text(encoding="utf-8"))
        query=(ROOT/"查询.sql").read_text(encoding="utf-8")
        rows=[list(row) for row in database.execute(query,case["params"])]
    return case,rows

if __name__=="__main__":
    case,rows=run_sample()
    print(case["project"],json.dumps(rows,ensure_ascii=False))
