"""Accuracy (%) of one run with upstream's MMStar_eval matching rule.

Usage: python harbor_parity/score.py <run dir>/GPT4o_mini/GPT4o_mini_MMStar.xlsx

MMStar_eval divides each capability by 250, which is only right for the full
1,500 questions, so for the 152-question subset this script reports the plain
accuracy over all rows. The per-row rule is the same as in
vlmeval/evaluate/mmstar.py.
"""
import json
import sys

import pandas as pd


def correct(predict, answer):
    answer = str(answer).lower().strip().replace("\n", " ")
    predict = str(predict).lower().strip().replace("\n", " ")
    try:
        if answer == predict[0]:
            return True
        elif predict[0] == "(" and answer == predict[1]:
            return True
        elif predict[0:7] == "option " and answer == predict[7]:
            return True
        elif predict[0:14] == "the answer is " and answer == predict[14]:
            return True
    except Exception:
        pass
    return False


data = pd.read_excel(sys.argv[1])
hits = {str(i): correct(p, a) for i, p, a in zip(data["index"], data["prediction"], data["answer"])}
fails = int(sum("Failed to obtain answer via API" in str(p) for p in data["prediction"]))
print(json.dumps({"n": len(hits), "correct": sum(hits.values()),
                  "accuracy": round(100 * sum(hits.values()) / len(hits), 2), "api_failures": fails}))
