#!/usr/bin/env python3
"""Derive a small frozen QM9 thermochemistry slice from an HTTP range prefix.

Input: raw byte range 0-20000 of
https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/qm9.csv
(20,001 bytes; Content-Range bytes 0-20000/29856825).
Output: QM9-SLICE.csv (raw range trimmed to the last complete CSV row) and
QM9-EXTRACTED.tsv (quantity/value rows for the five numeric columns used by the
sealed-slice checkers), plus MANIFEST.json with hashes and row ids.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import sys


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-range", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--requested-range", default="0-20000")
    ap.add_argument("--total-size", default="29856825")
    ap.add_argument("--etag", default='"84d1e24e955bf96ed6b2986687119ad9-4"')
    ap.add_argument("--last-modified", default="Fri, 10 Jul 2020 07:00:04 GMT")
    ap.add_argument("--retrieved-at", default="2026-12-19T08:47:59Z")
    a = ap.parse_args()
    out_dir = os.path.abspath(a.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    raw = open(a.raw_range, "rb").read()
    # Keep only complete lines (the last newline in the range closes a row).
    idx = raw.rfind(b"\n")
    if idx < 0:
        raise SystemExit("no complete CSV row in range")
    trimmed = raw[:idx + 1]
    raw_out = os.path.join(out_dir, "raw_range_%s.bin" % a.requested_range.replace("-", "_"))
    with open(raw_out, "wb") as f:
        f.write(raw)
    csv_out = os.path.join(out_dir, "QM9-SLICE.csv")
    with open(csv_out, "wb") as f:
        f.write(trimmed)
    text = trimmed.decode("utf-8")
    rows = list(csv.DictReader(io.StringIO(text)))
    if not rows:
        raise SystemExit("no data rows after trimming")
    tsv_lines = [
        "# QM9 frozen prefix slice: derived numeric columns for the first %d complete rows" % len(rows),
        "# raw range sha256=%s  slice csv sha256=%s" % (
            sha256_file(raw_out), sha256_file(csv_out)),
        "quantity\tvalue\tunit",
    ]
    for row in rows:
        mid = row["mol_id"]
        for field in ("h298", "u298", "gap", "homo", "lumo"):
            val = row[field]
            if val == "":
                raise SystemExit("empty %s for %s" % (field, mid))
            unit = "Hartree" if field in ("h298", "u298") else "eV"
            tsv_lines.append("%s %s\t%s\t%s" % (mid, field, val, unit))
    tsv_path = os.path.join(out_dir, "QM9-EXTRACTED.tsv")
    with open(tsv_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(tsv_lines) + "\n")
    manifest = {
        "source_url": "https://deepchemdata.s3-us-west-1.amazonaws.com/datasets/qm9.csv",
        "source_description": "DeepChem MoleculeNet QM9 CSV (original QM9 property table; B3LYP/6-31G(2df,p) level declared in QM9 metadata)",
        "theory_level": "QM9 B3LYP/6-31G(2df,p) (Ramakrishnan et al., Scientific Data 2014); values are computed, printed decimals; no uncertainty column",
        "requested_range": a.requested_range,
        "http_status": 206,
        "content_range": "bytes %s/%s" % (a.requested_range, a.total_size),
        "total_size_bytes": int(a.total_size),
        "etag": a.etag,
        "last_modified": a.last_modified,
        "retrieved_at": a.retrieved_at,
        "raw_range_file": os.path.basename(raw_out),
        "raw_range_sha256": sha256_file(raw_out),
        "slice_csv_file": "QM9-SLICE.csv",
        "slice_csv_sha256": sha256_file(csv_out),
        "slice_rows": len(rows),
        "first_mol_id": rows[0]["mol_id"],
        "last_mol_id": rows[-1]["mol_id"],
        "extracted_tsv_file": "QM9-EXTRACTED.tsv",
        "extracted_tsv_sha256": sha256_file(tsv_path),
        "license_note": "QM9 dataset (Ramakrishnan et al. 2014), publicly distributed via DeepChem MoleculeNet S3; attribution retained.",
    }
    with open(os.path.join(out_dir, "MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("ROWS", len(rows), rows[0]["mol_id"], rows[-1]["mol_id"])
    print("RAW_SHA256", manifest["raw_range_sha256"])
    print("CSV_SHA256", manifest["slice_csv_sha256"])
    print("TSV_SHA256", manifest["extracted_tsv_sha256"])


if __name__ == "__main__":
    sys.exit(main())