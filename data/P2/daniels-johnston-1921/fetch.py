"""Fetch the source of the data set daniels-johnston-1921 and check the numbers.

F. Daniels and E. H. Johnston, "The thermal decomposition of gaseous nitrogen pentoxide. A monomolecular reaction",
Journal of the American Chemical Society 43, 53-71 (1921), doi:10.1021/ja01434a007.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write   write extract/rate-constants.csv again from extract/table-6.csv

The numbers are typed from the page images, so the program cannot read them from the scan. The scan is there for a person
who wants to compare. Date of the first download: 2026-12-22.

The checks:
  * each row of the two runs: the rise is the pressure minus the start pressure; the pentoxide p that has reacted gives
    the rise through the dissociation constant of N2O4 in Table I; two rows give the printed k;
  * the averages of Tables II and VI, and the average critical increment, are those of the paper;
  * rate-constants.csv is what table-6.csv gives, and its Arrhenius line has the activation energy of the paper.
Rows of the paper that do not fit are in KNOWN. The extract keeps the printed numbers.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://zenodo.org/api/records/2110604/files/article.pdf/content"
PDF = "ja01434a007.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
START = {"run-11": 308.2, "run-26": 331.3}       # mmHg of pentoxide at the start, Table II
DISSOCIATION = {"run-11": 25.83, "run-26": 101.6}  # a^2/(1 - a) times the pressure of O2 in mmHg, Table I at 35 and 55 C
KNOWN = {
    ("run-11", 240, "k"): "k is 6.89 in print and 7.40 from the two values of p; p = 259.9 in place of 260.9 fits both neighbours",
    ("run-11", 280, "k"): "k is 7.22 in print and 6.69 from the two values of p; the same misprint of p at 240 min",
    ("run-26", 9, "rise"): "P less the start pressure is 208.5 and the rise is 207.7 in print; P = 539.0 fits",
}
GAS = 8.314462618e-3                               # kJ/(mol K)
MISPRINT = (25, 0.00801, 0.00201)                  # Table VI; Table II has 0.00201 for run 3, and the average needs it

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        fault(f"{what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check_run(name):
    start, c = START[name], DISSOCIATION[name]
    met, before, ks = set(), None, []
    for row in table(name):
        t, p = row["t_min"], row["p_mmHg"]
        if math.isinf(t):
            near(f"{name}, the end", p, start, 0.001)
            continue
        misfit = {"rise": abs(row["P_mmHg"] - start - row["rise_mmHg"]) > 0.051}
        x = c / (p / 2)                                       # one O2 for two N2O5
        a = (-x + math.sqrt(x * x + 4 * x)) / 2               # the part of the N2O4 that is NO2
        misfit["p"] = abs((0.5 + a) * p - row["rise_mmHg"]) > 0.7
        if before:
            k = 1e3 * math.log((start - before[1]) / (start - p)) / (t - before[0])
            ks.append(row["k_e3_per_min"])
            misfit["k"] = abs(k / ks[-1] - 1) > 0.01
        for what, bad in misfit.items():
            key = (name, int(t), what)
            if bad and key not in KNOWN:
                fault(f"{name}, {t:g} min: {what} does not fit the row")
            elif bad:
                met.add(key)
        before = (t, p)
    for key in KNOWN:
        if key[0] == name and key not in met:
            fault(f"{key} is in KNOWN and fits now")
    return sum(ks) / len(ks)


def averages():
    """Table VI: for each temperature the constants of the runs, and the printed average."""
    out = {}
    for row in table("table-6"):
        runs, mean = out.setdefault(int(row["T_C"]), ([], []))
        k = row["k_per_min"]
        if (int(row["T_C"]), k) == MISPRINT[:2]:
            k = MISPRINT[2]
        (mean if row["average"] else runs).append(k)
    return {t: (runs, mean[0] if mean else runs[0]) for t, (runs, mean) in out.items()}


def rate_constants():
    lines = ["T_C,T_K,k_per_s,u_per_s,runs,solid"]
    for t, (runs, mean) in sorted(averages().items(), reverse=True):
        n, u = len(runs), "nan"
        if n > 1:
            m = sum(runs) / n
            u = "%.2g" % (math.sqrt(sum((k - m) ** 2 for k in runs) / (n - 1) / n) / 60)
        lines.append(f"{t},{t + 273.15:.2f},{mean / 60:.4g},{u},{n},{int(t == 0)}")
    return "\n".join(lines) + "\n"


def line(xs, ys):
    """The slope of the straight line through the points and its standard error."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    rest = sum((y - my - b * (x - mx)) ** 2 for x, y in zip(xs, ys))
    return b, math.sqrt(rest / (n - 2) / sxx)


def check():
    second = {(int(r["T_C"]), int(r["run"])): r for r in table("table-2-averages")}
    for name, at in (("run-11", 35), ("run-26", 55)):
        row = second[at, int(name[4:])]
        near(name + ", start pressure", START[name], row["Pi_mmHg"], 0)
        near(name + ", mean k", check_run(name), row["k_e3_per_min"], 0.001 * row["k_e3_per_min"])

    for t, (runs, mean) in averages().items():
        near(f"Table VI, average at {t} C", sum(runs) / len(runs), mean, 0.01 * mean)
        ks = [r["k_e3_per_min"] / 1e3 for (at, run), r in second.items() if at == t and run != 25]
        for a, b in zip(sorted(runs), sorted(ks)):          # run 25 is not in the average, as the paper says
            near(f"Tables II and VI at {t} C", a, b, 0.011 * b)
    for r in table("table-7"):
        if not r["solid"]:
            near(f"Table VII at {r['T_C']:g} C", r["k_observed_per_min"], averages()[int(r["T_C"])][1], 0)

    with open(os.path.join(HERE, "extract", "rate-constants.csv"), encoding="utf-8") as f:
        if f.read() != rate_constants():
            fault("rate-constants.csv is not what table-6.csv gives; run fetch.py --write")
    ks = table("rate-constants")
    x, y = [1 / r["T_K"] for r in ks], [math.log(r["k_per_s"]) for r in ks]
    steps = [(y[i] - y[i + 1]) / (x[i + 1] - x[i]) * GAS / 4.184e-3 for i in range(len(x) - 1)]
    near("the average critical increment, cal/mol", sum(steps) / len(steps), 24700, 150)
    b, e = line(x, y)
    near("the activation energy, kJ/mol", -b * GAS, 24700 * 4.184e-3, 1)
    print(f"{len(ks)} temperatures; the line of ln k against 1/T gives {-b * GAS:.1f} kJ/mol with the error {e * GAS:.1f}")
    print(f"{len(KNOWN)} rows of the paper are known not to fit; see KNOWN")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[PDF]:
        fault("the scan is not the file that was read for this data set; compare the tables by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--write":
        with open(os.path.join(HERE, "extract", "rate-constants.csv"), "w", encoding="utf-8") as f:
            f.write(rate_constants())
        return 0
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
