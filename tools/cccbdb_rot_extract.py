#!/usr/bin/env python3
"""Extract a small frozen CCCBDB rotational-constants table from saved HTML pages.

Input: a directory containing exp2x_<casno>.html files fetched from
https://cccbdb.nist.gov/exp2x.asp?casno=<casno>&charge=0
Output: EXTRACTED.tsv and MANIFEST.json in the output directory.

Only the first experimental A,B,C triplet and the first product-of-moments
value in each page are extracted.  No network is touched here; the raw pages are
kept beside the derived TSV so their sha256 can be rechecked offline.
"""
import argparse
import hashlib
import html
import json
import os
import re
import sys

CASES = [
    ("7732185", "773-18-5", "water"),
    ("50000", "50-00-0", "formaldehyde"),
    ("67561", "67-56-1", "methanol"),
    ("67641", "67-64-1", "acetone"),
    ("71432", "71-43-2", "benzene"),
    ("74828", "74-82-8", "methane"),
]


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def tensor_to_decimal(x):
    from decimal import Decimal
    return Decimal(x)


def strip_tags(x):
    return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()


def parse_page(path):
    s = open(path, encoding="utf-8", errors="ignore").read()
    h = re.search(r"<h1>(.*?)</h1>", s, re.S | re.I)
    molecule = re.sub(r"\s+", " ", strip_tags(h.group(1))).strip() if h else "?"
    # rotational constants table (first table after the heading occurrence)
    i = s.find("Rotational Constants (cm")
    if i < 0:
        raise SystemExit("rotational constants heading missing: " + path)
    seg = s[i:i + 6000]
    j = seg.find("</table>")
    seg = seg[:j]
    tds = [strip_tags(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", seg, re.S | re.I)]
    nums = []
    for x in tds:
        try:
            tensor_to_decimal(x.replace(" ", ""))
            nums.append(x.replace(" ", ""))
        except Exception:
            pass
    if len(nums) < 3:
        raise SystemExit("fewer than three rotational constants: " + path)
    refm = re.search(r'<td[^>]*class="ref"[^>]*>(.*?)</td>', seg, re.S | re.I)
    reference = strip_tags(refm.group(1)) if refm else ""
    k = s.find("Product of moments of inertia")
    if k < 0:
        raise SystemExit("product-of-inertia heading missing: " + path)
    seg2 = s[k:k + 1800]
    tds2 = [strip_tags(x) for x in re.findall(r"<td[^>]*>(.*?)</td>", seg2, re.S | re.I)]
    if not tds2:
        raise SystemExit("product-of-inertia value missing: " + path)
    iprod = tds2[0].replace(" ", "")
    unit = tds2[1].replace(" ", "") if len(tds2) > 1 else ""
    # normalize the unit text to ASCII
    unit = unit.replace("\u00c5", "Angstrom")
    tensor_to_decimal(iprod)
    return {
        "molecule": molecule,
        "rotational_constants_cm-1": {"A": nums[0], "B": nums[1], "C": nums[2]},
        "reference": reference,
        "product_of_moments_of_inertia": iprod,
        "product_unit": unit,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--raw-dir", required=True)
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--retrieved-at", default="2026-12-19T08:42:00Z")
    ap.add_argument("--cases-json", default="",
                    help="optional JSON file with a list of [casno, cas_display, slug] triples")
    a = ap.parse_args()
    raw_dir = os.path.abspath(a.raw_dir)
    out_dir = os.path.abspath(a.out_dir)
    os.makedirs(out_dir, exist_ok=True)
    cases = CASES
    if a.cases_json:
        cases = [tuple(x) for x in json.load(open(a.cases_json, encoding="utf-8"))]
    manifest = {"retrieved_at": a.retrieved_at, "pages": []}
    tsv_lines = [
        "# CCCBDB experimental rotational constants and products of moments of inertia",
        "# Frozen derived snapshot; raw HTML pages kept under raw/ and hashed in MANIFEST.json",
        "quantity\tvalue\tunit",
    ]
    for casno, cas_display, slug in cases:
        fn = "exp2x_%s.html" % casno
        path = os.path.join(raw_dir, fn)
        if not os.path.exists(path):
            raise SystemExit("missing raw page: " + path)
        parsed = parse_page(path)
        url = "https://cccbdb.nist.gov/exp2x.asp?casno=%s&charge=0" % casno
        # copy raw page into the repo snapshot directory under raw/
        raw_out = os.path.join(out_dir, "raw", fn)
        os.makedirs(os.path.dirname(raw_out), exist_ok=True)
        if os.path.abspath(path) != os.path.abspath(raw_out):
            import shutil
            shutil.copyfile(path, raw_out)
        rc = parsed["rotational_constants_cm-1"]
        tsv_lines.append("%s A\t%s\tcm^-1" % (slug, rc["A"]))
        tsv_lines.append("%s B\t%s\tcm^-1" % (slug, rc["B"]))
        tsv_lines.append("%s C\t%s\tcm^-1" % (slug, rc["C"]))
        tsv_lines.append("%s Iprod\t%s\tamu^3 Angstrom^6" % (
            slug, parsed["product_of_moments_of_inertia"]))
        manifest["pages"].append({
            "slug": slug,
            "casno": casno,
            "cas_display": cas_display,
            "molecule": parsed["molecule"],
            "url": url,
            "raw_file": "raw/" + fn,
            "raw_sha256": sha256_file(raw_out),
            "rotational_constants_cm-1": rc,
            "reference": parsed["reference"],
            "product_of_moments_of_inertia": parsed["product_of_moments_of_inertia"],
            "product_unit": parsed["product_unit"],
        })
    tsv_path = os.path.join(out_dir, "EXTRACTED.tsv")
    with open(tsv_path, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(tsv_lines) + "\n")
    manifest["extracted_file"] = "EXTRACTED.tsv"
    manifest["extracted_sha256"] = sha256_file(tsv_path)
    manifest["license_note"] = (
        "NIST Standard Reference Database 69: CCCBDB; public NIST web data; "
        "per-page experimental references retained in this manifest."
    )
    with open(os.path.join(out_dir, "MANIFEST.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("WROTE", tsv_path, "sha256", manifest["extracted_sha256"])
    print("WROTE", os.path.join(out_dir, "MANIFEST.json"))


if __name__ == "__main__":
    sys.exit(main())