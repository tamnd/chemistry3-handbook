#!/usr/bin/env python3
"""The water-gas reaction in two tables, of 1945 and of 1998: get the sources and check the numbers.

usage:
  python3 -I fetch.py DIR       download the paper and the four text files to DIR, compare checksums and rows, then check
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
PAPER = "https://nvlpubs.nist.gov/nistpubs/jres/34/jresv34n2p143_A1b.pdf"
TABLE = "https://janaf.nist.gov/tables/{}.txt"
R = 8.314462618e-3

# Table 8 minus Table 11 where the paper does not agree with itself. At 500 and 1100 K the slip is in Table 11.
# At 800 K it is one digit of Table 8: it prints 13.22846 for steam, and its own constant 1.943 times 10 to the 13 has the logarithm 13.2885.
KNOWN = {
    (500.0, "log10_K_C_H2O"): 0.0195,
    (500.0, "log10_K_CO_H2O"): 0.0196,
    (800.0, "log10_K_C_H2O"): 0.0600,
    (800.0, "log10_K_CO_H2O"): 0.0600,
    (1100.0, "log10_K_C_H2O"): -0.0022,
}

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


def get(url, path):
    if not os.path.exists(path):
        request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
        time.sleep(5)


def check():
    old = {float(r["T_K"]): {k: float(v) for k, v in r.items()} for r in table("extract", "wagman1945")}
    new = {}
    for r in table("extract", "gibbs"):
        g, k = float(r["dfG_kJ_per_mol"]), float(r["log10_Kf"])
        new.setdefault(r["substance"], {})[float(r["T_K"])] = (g, k)
        if abs(-g / (R * float(r["T_K"]) * math.log(10)) - k) > 0.0016:
            fault(f"{r['substance']} at {r['T_K']} K: the Gibbs energy and the logarithm do not agree")
    for t, r in old.items():
        # the third reaction is the second minus the first (at 1100 K the page misses this by 0.0022), and the last column is a power of ten
        if abs(r["log10_K_C_H2O"] - r["log10_K_C_CO2"] - r["log10_K_CO_H2O"]) > (0.0023 if t == 1100 else 0.000021):
            fault(f"1945 at {t:g} K: the three reactions do not add up")
        if abs(math.log10(r["K_CO_H2O"]) - r["log10_K_CO_H2O"]) > 0.0003:
            fault(f"1945 at {t:g} K: K is not the power of ten of its logarithm")
    # Table 8 of the same paper has the logarithm of the constant of formation: each reaction is a difference of rows
    for r in table("extract", "wagman1945-formation"):
        t, h, co, co2 = (float(r[k]) for k in ("T_K", "log10_Kf_H2O", "log10_Kf_CO", "log10_Kf_CO2"))
        parts = {"log10_K_C_CO2": 2 * co - co2, "log10_K_C_H2O": co - h, "log10_K_CO_O2": co2 - co, "log10_K_CO_H2O": co2 - co - h}
        for column, value in parts.items():
            gap = value - old[t][column]
            known = KNOWN.get((t, column), 0)
            if abs(gap - known) > 0.0006:
                fault(f"1945 at {t:g} K: {column} of Table 11 and the difference from Table 8 are {gap:+.5f} apart")
            if known:
                print(f"known slip at {t:g} K in {column}: Table 8 gives {value:.5f}, Table 11 prints {old[t][column]:.5f}")
    for name in ("wagman1945", "wagman1945-formation"):
        if [[float(v) for v in r.values()] for r in table("extract", name)] != [[float(v) for v in r.values()] for r in table("typed-again", name)]:
            fault(f"{name}: the two typings differ")
    print("T in K, K of 1998, K of 1945, ratio, and the difference 1945 minus 1998 in log Kf of CO, H2O, CO2")
    for t in sorted(new["CO"]):
        o = old[298.16 if t < 299 else t]
        k = math.exp(-(new["CO2"][t][0] - new["CO"][t][0] - new["H2O"][t][0]) / (R * t))
        a, b, c = o["log10_K_C_CO2"], o["log10_K_C_H2O"], o["log10_K_CO_O2"]
        parts = {"CO": a + c, "H2O": a + c - b, "CO2": a + 2 * c}
        d = "  ".join(f"{parts[s] - new[s][t][1]:+.3f}" for s in ("CO", "H2O", "CO2"))
        print(f"{t:7g} {k:10.4g} {o['K_CO_H2O']:10.4g} {k / o['K_CO_H2O']:6.3f}   {d}")
        if not 1.04 < k / o["K_CO_H2O"] < (1.10 if t == 500 else 1.055):
            fault(f"the ratio at {t:g} K is not what CITATION.md says")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: w for w, name in (line.split() for line in f)}
    get(PAPER, os.path.join(out, "wagman1945.pdf"))
    rows = table("extract", "gibbs")
    for name in sorted({r["table"] for r in rows}):
        path = os.path.join(out, name + ".txt")
        get(TABLE.format(name), path)
        with open(path, encoding="utf-8") as f:
            source = {line.split("\t")[0]: line.split("\t") for line in f}
        for r in rows:
            if r["table"] == name:
                for column, k in (("dfG_kJ_per_mol", 6), ("log10_Kf", 7)):
                    if float(source[r["T_K"]][k]) != float(r[column]):
                        fault(f"{name} at {r['T_K']} K: {column}")
    for name in sorted(want):
        if "/" not in name and sha256(os.path.join(out, name)) != want[name]:
            fault(f"{name} is not the file that was read for this data set")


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
