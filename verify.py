from demo import run_sample
case,rows=run_sample()
assert rows==case["expected"],(rows,case["expected"])
print("PASS:",case["project"],len(rows),"rows")
