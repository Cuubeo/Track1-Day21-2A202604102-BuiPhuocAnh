"""In input theo lô (chỉ id + input, KHÔNG có ground truth) để dán vào Chat App.
Cách dùng: python3 scripts/export_inputs.py [kich_thuoc_lo=8]"""
import csv, sys
n = int(sys.argv[1]) if len(sys.argv) > 1 else 8
rows = list(csv.DictReader(open("2-dataset.csv", encoding="utf-8-sig")))
for i in range(0, len(rows), n):
    print(f"===== LÔ {i//n+1} =====")
    for r in rows[i:i+n]:
        print(f"{r['id']}\t{r['input']}")
    print()
