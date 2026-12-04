"""Issue #134 task 2.2: list every bottle whose year a human can read but our reader missed or read wrong, with the
print-line texts of its crops, so the cause can be checked by eye. Also writes the 2.1 audit sheets (bottles whose
year the lecturer marked '?'), WITHOUT the operator's decision (it would bias the labellers).

Run from the repo root:  python <path>/year_review.py --out ../year_review
Output is LOCAL and OUTSIDE the repo (it holds logfile years): never commit it, never post it. Post counts only."""
import argparse
import importlib.util
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, "src")
spec = importlib.util.spec_from_file_location("acc", "src/35_acceptance.py")
acc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(acc)
bm = acc.bm
RECS = ["14_55", "14_43", "13_44", "14_32", "13_15"]

ap = argparse.ArgumentParser()
ap.add_argument("--out", required=True, help="a folder OUTSIDE the repo, e.g. ../year_review")
ap.add_argument("--ocr", default="results/19_inspect/{rec}/ocr_band7_min1usc2a.csv", help="voted OCR file (13_32 candidate)")
ap.add_argument("--crops", default="results/19_inspect/{rec}/ocr_crops_band7.csv", help="per-crop readings of that reader")
ap.add_argument("--audit-per-recording", type=int, default=15)
args = ap.parse_args()
out = Path(args.out)
if out.resolve().is_relative_to(Path.cwd().resolve()):
    raise SystemExit("--out must be outside the repo: these files hold logfile years")
out.mkdir(parents=True, exist_ok=True)
opts = type("A", (), {"classifier": "none", "predictions": None, "ocr": args.ocr})

summary = []
for rec in RECS:
    b = bm.scored(acc.presented(rec, opts))
    truth = b.log_year.map(bm.to_year)
    truth = truth.where(truth.between(2000, 2060))
    ours = b.ocr_year.map(bm.to_year)
    pc = pd.read_csv(args.crops.format(rec=rec), dtype={"text": str, "year": str})
    pc["text"] = pc.text.fillna("").str.strip()
    lines = pc[pc.text != ""].assign(vt=lambda d: d.view + " f" + d.frame.astype(str) + ": " + d.text)
    texts = lines.groupby("global_id").vt.agg(" || ".join)
    years = pc[pc.year.notna()].groupby("global_id").year.agg(lambda s: ",".join(sorted(set(s.astype(str)))))

    status = pd.Series("ok", index=b.index)
    status[truth.isna()] = "lecturer ?"
    status[truth.notna() & ours.isna()] = "missed"
    status[truth.notna() & ours.notna() & (ours != truth)] = "wrong"
    review = b.loc[status.isin(["missed", "wrong"]), ["global_id", "log_pos"]].copy()
    review["status"] = status[review.index]
    review["year_lecturer"] = b.log_year[review.index]
    review["year_ours"] = b.ocr_year[review.index]
    review["years_in_crops"] = review.global_id.map(years)
    review["line_texts"] = review.global_id.map(texts)
    review["first_cause"] = [
        "wrong year" if s == "wrong" else "no line read" if pd.isna(t) else "line read, no year" if pd.isna(y)
        else "year in a crop, vote dropped it" for s, t, y in zip(review.status, review.line_texts, review.years_in_crops)]
    review["cause"] = ""                      # fill in by hand: one of the categories in the guide
    review["note"] = ""
    review.sort_values(["status", "first_cause"]).to_csv(out / f"review_{rec}.csv", index=False)

    unread = b[status == "lecturer ?"]
    sample = unread.sample(min(args.audit_per_recording, len(unread)), random_state=134)
    sheet = sample[["global_id", "log_pos"]].assign(year_visible="", where_seen="", note="")
    for who in ("labeller_A", "labeller_B"):
        sheet.to_csv(out / f"audit_{rec}_{who}.csv", index=False)
    summary.append({"recording": rec, "readable": int(truth.notna().sum()), "read ok": int((status == "ok").sum()),
                    "wrong": int((status == "wrong").sum()), "missed": int((status == "missed").sum()),
                    "lecturer ?": len(unread), "audit sample": len(sample),
                    **review.first_cause.value_counts().to_dict()})
s = pd.DataFrame(summary).fillna(0)
print(s.to_string(index=False))
print(f"\nSaved to {out.resolve()} (LOCAL: logfile years, never commit or post the files; post counts only)")
