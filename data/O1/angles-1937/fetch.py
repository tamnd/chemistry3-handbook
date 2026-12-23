#!/usr/bin/env python3
"""Angles of Hughes, Ingold, Masterman and Scott, 1937: get the images of the five pages and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the images of the five pages to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "https://archive.org/download/sim_journal-of-the-chemical-society_1937_0/page/leaf{}_w1100.jpg"
SCAN = -1035                                   # the image of page p has the number p - 1035
NAMES = ("octyl", "phenylethyl", "pure", "made-from-alcohol")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the others are the page images."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def near(what, got, printed, within):
    if abs(got - printed) > within:
        fault(f"{what}: {got:.2f} from the other columns and {printed} on the page")


def check():
    for name in NAMES:
        first, again = table("extract", name), table("typed-again", name)
        if first != again:
            fault(f"{name}: the two typings differ")
        print(f"{name}: {len(first)} rows, typed two times")
    pure = {(r["substance"], r["quantity"]): float(r["value"]) for r in table("extract", "pure")}
    turn, angle = "specific rotation", "angle at 10 cm"
    for r in table("extract", "octyl"):
        what = f"octyl {r['halide_rotation']} to {r['product_rotation']}"
        halide, product = float(r["halide_rotation"]), float(r["product_rotation"])
        corrected = float(r["product_rotation_for_pure_halide"])
        near(what, abs(product / halide) * pure[r["halide"], turn], abs(corrected), 0.05)
        near(what, 100 * abs(corrected) / pure[r["product"], turn], abs(float(r["kept_percent"])), 0.7)
        if halide * product > 0 or product * corrected < 0:
            fault(f"{what}: a sign does not fit")
        if r["sn2_percent"] and float(r["sn2_percent"]) + float(r["sn1_percent"]) != 100:
            fault(f"{what}: the two shares do not make 100")
    kept = {}
    for r in table("extract", "phenylethyl"):
        halide, product = float(r["halide_angle"]), float(r["product_angle"])
        if halide * product > 0:
            fault(f"run {r['run']}: the sign does not change")
        if r["product_angle_for_standard_halide"]:
            corrected = product / halide * pure["1-phenylethyl chloride", angle]
            near(f"run {r['run']}", corrected, float(r["product_angle_for_standard_halide"]), 0.3)
            if r["purity"][0] == "-":
                kept.setdefault((r["purity"].split()[0], r["product"]), []).append(float(r["product_angle_for_standard_halide"]))
    for (printed, product), values in kept.items():
        near(f"purity {printed}", 100 * sum(values) / len(values) / pure[product, angle], float(printed), 0.1)
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    want = sums()
    pages = sorted({int(r["page"]) for name in NAMES for r in table("extract", name)})
    for page in pages:
        path = os.path.join(out, f"p{page}.jpg")
        if not os.path.exists(path):
            request = urllib.request.Request(IMAGE.format(page + SCAN), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
                f.write(got.read())
            time.sleep(5)
        if sha256(path) != want[f"p{page}.jpg"]:
            fault(f"p{page}.jpg is not the image of 2026-12-23. When the server is busy it sends a picture without a page: "
                  "remove the file and ask again later. Else compare the numbers by eye")
    print(f"{len(pages)} page images in {out}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
