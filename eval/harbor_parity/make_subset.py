"""Write the 152-question Harbor parity subset as $LMUData/MMStar.tsv.

Usage: python harbor_parity/make_subset.py <full MMStar.tsv> <LMUData dir>

The rows are copied unchanged from the full MMStar.tsv (Lin-Chen/MMStar,
revision bc98d668301da7b14f648724866e57302778ab27). The file is named MMStar.tsv
so that upstream run.py loads it as the MMStar dataset with no code change.
"""
import csv
import os
import sys

csv.field_size_limit(sys.maxsize)
here = os.path.dirname(os.path.abspath(__file__))
keep = set(open(os.path.join(here, "parity_indices.txt")).read().split())
src, out_dir = sys.argv[1], sys.argv[2]
os.makedirs(out_dir, exist_ok=True)
n = 0
with open(src, newline="") as f, open(os.path.join(out_dir, "MMStar.tsv"), "w", newline="") as g:
    r = csv.reader(f, delimiter="\t")
    w = csv.writer(g, delimiter="\t", quoting=csv.QUOTE_ALL)
    header = next(r)
    w.writerow(header)
    i = header.index("index")
    for row in r:
        if row[i] in keep:
            w.writerow(row)
            n += 1
assert n == len(keep) == 152, n
print(f"wrote {n} rows to {out_dir}/MMStar.tsv")
