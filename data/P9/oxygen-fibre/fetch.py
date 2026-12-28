#!/usr/bin/env python3
"""A glowing fibre that measures oxygen: seven calibrations, and three of them paired with the pressure of a second instrument.

usage:
  python3 -I fetch.py --check          compute the last column of extract/steps.csv again from extract/fits.csv; no network
  python3 -I fetch.py --check FILE     read the archive (the zip file) and compare both files with it
  python3 -I fetch.py --write FILE     the same, and write the files of extract/
  python3 -I fetch.py --download FILE  get the archive (110 MB) from Zenodo, after a look at its robots.txt

Only the folder CalibrationData of the archive is read. The archive also has measurements in animals. They are not used.

A file ..._1D_Lifetime.txt holds the fit of its authors, tau = I0 / (1 + k0 p) + f, and 140 lifetimes in rising order without their pressures.
The file oxylite_2021_04_21.txt is the record of a second instrument in the same gas: time, pressure of oxygen, temperature, ten times in a second.
In each run the pressure went up in 14 steps of 5.03 minutes. We take the mean pressure of the last half minute of each step,
cut the 140 lifetimes into 14 groups of ten, the longest first, and put the two lists side by side. This pairing is ours.
"""

import csv
import io
import os
import statistics
import sys
import urllib.request
import urllib.robotparser
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://zenodo.org/records/7568650/files/DataFiberOxygenSensor.zip"
ROOT = "DataFiberOxygenSensor/Data/CalibrationData/"
RUNS = [
    (1, "Fiber1_20210421/CalibOutput/calib_2021042124C_1D_Lifetime.txt"),
    (1, "Fiber1_20210421/CalibOutput/calib_2021042130C_1D_Lifetime.txt"),
    (1, "Fiber1_20210421/CalibOutput/calib_2021042137C_1D_Lifetime.txt"),
    (2, "Fiber2_20210426/CalibOutput/calib_2021042624C_1D_Lifetime.txt"),
    (2, "Fiber2_20210426/CalibOutput/calib_2021042630C_1D_Lifetime.txt"),
    (2, "Fiber2_20210426/CalibOutput/calib_2021042637C_1D_Lifetime.txt"),
    (3, "Fiber3_20210428/CalibOutput/calib_2021042824C_1D_Lifetime.txt"),
]
RECORD = "Fiber1_20210421/oxylite_2021_04_21.txt"
FIRST_END = (14.2, 128.4, 235.3)   # minutes of the record: the end of the first step of each run of fibre 1
STEP = 5.03                        # minutes from the end of one step to the end of the next one
HEAD_FITS = "fibre,temperature_c,i0_us,i0_error,k_per_mmhg,k_error,rest_us,rest_error"
HEAD_STEPS = "temperature_c,step,pressure_mmhg,lifetime_us,spread_us,pressure_from_fit_mmhg"


def download(path):
    robots = urllib.robotparser.RobotFileParser("https://zenodo.org/robots.txt")
    robots.read()
    if not robots.can_fetch("*", URL):
        sys.exit("robots.txt does not allow this address")
    with urllib.request.urlopen(URL, timeout=120) as r, open(path, "wb") as f:
        while part := r.read(1 << 20):
            f.write(part)


def calibration(text):
    out = {}
    for line in text.replace("\r", "\n").split("\n"):
        w = line.split()
        if w and (w[0] in ("I", "TCalib") or w[0].startswith(("p_", "dp_"))):
            out[w[0]] = [float(x) for x in w[1:]]
    return out


def back(tau, i0, k, rest):
    """The pressure that the fit of the authors gives for a lifetime."""
    return round((i0 / (tau - rest) - 1) / k, 1) + 0.0   # + 0.0 turns -0.0 into 0.0


def read(path):
    with zipfile.ZipFile(path) as z:
        runs = [(fibre, calibration(z.read(ROOT + name).decode("latin1"))) for fibre, name in RUNS]
        record = []
        for line in z.read(ROOT + RECORD).decode("latin1").splitlines()[9:]:
            w = line.split("\t")
            record.append((float(w[0]) / 60, float(w[1])))
    fits, steps = HEAD_FITS + "\n", HEAD_STEPS + "\n"
    for n, (fibre, c) in enumerate(runs):
        i0, k, rest = c["p_I0"][0], c["p_k0"][0], c["p_f"][0]
        warm = c["TCalib"][0]
        fits += f"{fibre},{warm:.2f},{i0:.2f},{c['dp_I0'][0]:.2f},{k:.5f},{c['dp_k0'][0]:.5f},{rest:.2f},{c['dp_f'][0]:.2f}\n"
        if fibre != 1:
            continue
        taus = sorted(c["I"], reverse=True)
        assert len(taus) == 140
        for s in range(14):
            end = FIRST_END[n] + s * STEP
            p = statistics.fmean(p for t, p in record if end - 0.6 < t <= end - 0.1)
            ten = taus[10 * s:10 * s + 10]
            tau = round(statistics.fmean(ten), 1)
            steps += f"{warm:.2f},{s + 1},{p:.1f},{tau:.1f},{statistics.stdev(ten):.1f},{back(tau, round(i0, 2), round(k, 5), round(rest, 2)):.1f}\n"
    return {"fits.csv": fits, "steps.csv": steps}


def kept(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return f.read()


def main(args):
    if args[:1] == ["--download"] and len(args) == 2:
        download(args[1])
        return 0
    if args == ["--check"]:
        fit = {r["temperature_c"]: [float(r[c]) for c in ("i0_us", "k_per_mmhg", "rest_us")] for r in csv.DictReader(io.StringIO(kept("fits.csv")))}
        bad = 0
        for r in csv.DictReader(io.StringIO(kept("steps.csv"))):
            p = back(float(r["lifetime_us"]), *fit[r["temperature_c"]])
            if f"{p:.1f}" != r["pressure_from_fit_mmhg"]:
                print("fault:", r)
                bad = 1
        print("not good" if bad else "good")
        return bad
    if len(args) == 2 and args[0] in ("--check", "--write"):
        bad = 0
        for name, text in read(args[1]).items():
            if args[0] == "--write":
                os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
                with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8") as f:
                    f.write(text)
            elif kept(name) != text:
                print("fault:", name, "is not what the archive gives")
                bad = 1
        print("not good" if bad else "good")
        return bad
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
