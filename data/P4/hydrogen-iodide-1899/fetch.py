"""Fetch the pages of the data set hydrogen-iodide-1899 and check the numbers.

M. Bodenstein, "Gasreaktionen in der chemischen Kinetik. II", Zeitschrift fuer Physikalische Chemie 29, 295-314 (1899),
doi:10.1515/zpch-1899-2919.

usage:
  python3 -I fetch.py DIR       download the images of the five pages to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are typed from the page images, so the program cannot read them from the scan. The images are there for a
person who wants to compare. Date of the first download: 2026-12-23.

The checks:
  * the average of the runs at each temperature is the constant of Table 32;
  * each run: with its k1, and with the K of the formula of Table 11, the rate law of the paper gives the x of the run;
  * k/K of Table 32 follows from Table 21 and Table 10;
  * the line of ln k1 against 1/T, and the trend of the ratio of the two constants.
Rows of the paper that do not fit are in KNOWN. The extract keeps the printed numbers.
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

ITEM = "sim_zeitschrift_physikalische_chemie_1899_29"
URL = "https://archive.org/download/{0}/{0}_jp2.zip/{0}_jp2%2F{0}_{1}.jp2&ext=jpg"
PAGES = {"0313": 302, "0317": 306, "0320": 309, "0321": 310, "0323": 312}      # the image and the printed page
HERE = os.path.dirname(os.path.abspath(__file__))
GAS = 8.314462618e-3                               # kJ/(mol K)
KNOWN = {
    # runs whose x, as printed, needs a k1 that is more than 5 percent from the printed one: temperature, minutes, x
    (427, 45, 0.6890): 0.169,
    (393, 30, 0.3534): 0.0357,
    (374, 720, 0.5426): 0.0135,
    (356, 360, 0.3329): 0.00654,
    (326, 720, 0.1126): 0.00107,
    (326, 1440, 0.3399): 0.00125,
    (326, 2880, 0.5914): 0.00127,
    (302, 3000, 0.6500): 0.000424,
}
RATIO_302 = (302, 0.000239, 0.000265)              # k/K in Table 32, and what Tables 21 and 10 give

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


def balance(celsius):
    """K = [H2][I2]/[HI]^2 from the formula under Table 11."""
    kelvin = celsius + 273
    return math.exp(-90.48 / kelvin - 1.5959 * math.log(kelvin) + 0.0055454 * kelvin + 2.6981)


def made(a, b, k1, K, minutes, n=1000):
    """The HI after some minutes: dx/dt = k1 (a - x/2)(b - x/2) - k1 K x^2, from x = 0."""
    def slope(x):
        return k1 * (a - x / 2) * (b - x / 2) - k1 * K * x * x
    x, h = 0.0, minutes / n
    for _ in range(n):
        x += h * slope(x + h / 2 * slope(x))
    return x


def constant_of(row, K):
    low, high = row["k1"] / 3, row["k1"] * 3
    for _ in range(25):
        mid = math.sqrt(low * high)
        if made(row["a"], row["b"], mid, K, row["time_min"]) < row["x"]:
            low = mid
        else:
            high = mid
    return low


def line(xs, ys):
    """The slope of the straight line through the points and its standard error."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    rest = sum((y - my - b * (x - mx)) ** 2 for x, y in zip(xs, ys))
    return b, math.sqrt(rest / (n - 2) / sxx)


def check():
    last, runs = table("table-32"), {}
    for row in table("tables-22-31"):
        runs.setdefault(row["t_C"], []).append(row)
    met = set()
    for row in last:
        t = row["t_C"]
        mean = sum(r["k1"] for r in runs[t]) / len(runs[t])
        near(f"the average of the runs at {t:g} C", mean, row["k1_found"], 0.018 * mean)
        for r in runs[t]:
            k, name = constant_of(r, balance(t)), (int(t), int(r["time_min"]), r["x"])
            if abs(k / r["k1"] - 1) <= 0.05:
                continue
            if name not in KNOWN:
                fault(f"the run {name}: x needs k1 = {k:.4g}, and {r['k1']:g} is printed")
            else:
                met.add(name)
                near(f"the run {name}", k, KNOWN[name], 0.005 * k)
    for name in set(KNOWN) - met:
        fault(f"{name} is in KNOWN and fits now")

    part = {r["t_C"]: r["xi_found"] for r in table("table-10")}
    for r in table("table-21"):
        t, xi = r["t_C"], part[r["t_C"]]
        got = r["k_found"] / (xi * xi / (4 * (1 - xi) ** 2))
        want = next(q["k_over_K"] for q in last if q["t_C"] == t)
        if t == RATIO_302[0]:
            near("k/K at 302 C, as printed", want, RATIO_302[1], 0)
            want = RATIO_302[2]
        near(f"k/K at {t:g} C", got, want, 0.016 * want)

    x = [1 / r["T_K"] for r in last]
    b, e = line(x, [math.log(r["k1_found"]) for r in last])
    near("the barrier forward, kJ/mol", -b * GAS, 165.5, 0.06)
    near("its error", e * GAS, 2.2, 0.06)
    both = [r for r in last if not math.isnan(r["k_over_K"])]
    c, u = line([1 / r["T_K"] for r in both], [math.log(r["k_over_K"] / r["k1_found"]) for r in both])
    print(f"{len(last)} temperatures; the line of ln k1 against 1/T gives {-b * GAS:.1f} kJ/mol with the error {e * GAS:.1f}")
    print(f"the ratio of the two constants has a slope of {-c * GAS:.1f} kJ/mol with the error {u * GAS:.1f}")
    print(f"{len(KNOWN)} runs of the paper are known not to fit; see KNOWN")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for image, page in PAGES.items():
        name = f"page-{page}.jpg"
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(ITEM, image), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=90) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(1)
        if sha256(path) != want[name]:
            print(f"{name} is not the image that was read for this data set; compare the tables by eye")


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
