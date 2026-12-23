"""Fetch the source of the data set liquid-chromatogram and check the extract.

M. Fischer, C. Schmidt, C. Zurek, S. Palkovits, R. Palkovits, "Automated analysis of HPLC chromatograms obtained during
the dehydration of N-Acetylglucosamine into 3-Acetamido-5-acetylfurane using Python", Zenodo (2023), record 10082436.

usage:
  python3 -I fetch.py DIR       read the five records out of the archive on Zenodo into the new, empty folder DIR,
                                write the extract from them in DIR, and compare it with extract/
  python3 -I fetch.py --check   check the extract only, without the network

The archive has 233 MB. The program asks only for the parts of it that hold the five records. It runs nothing from the
archive. Date of the first download: 2026-12-24.
"""

import hashlib
import io
import os
import sys
import urllib.request
import zipfile

URL = "https://zenodo.org/records/10082436/files/HPLC%20Data%20Analysis.zip?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))
BLOCK = 1 << 20
RECORDS = {                                        # name here: name in the archive
    "standard-1.00": "files_short_210/MF-CS-Pr-1.txt",
    "standard-0.50": "files_short_210/MF-CS-Pr-2.txt",
    "standard-0.25": "files_short_210/MF-CS-Pr-3.txt",
    "standard-0.10": "files_short_210/MF-CS-Pr-4.txt",
    "blank": "files_short_210/MF-CS-Pro-5.txt",
}
AREAS = {"standard-1.00": 124424, "standard-0.50": 59547, "standard-0.25": 29191, "standard-0.10": 11707, "blank": -215}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


class Far(io.RawIOBase):
    """A file on a server that is read in blocks of 1 MB."""

    def __init__(self, url):
        self.url, self.place, self.blocks = url, 0, {}
        self.size = int(self.ask(0, 0)[1].split("/")[-1])

    def ask(self, first, last):
        q = urllib.request.Request(self.url, headers={"User-Agent": "handbook-reader/1.0", "Range": f"bytes={first}-{last}"})
        with urllib.request.urlopen(q, timeout=60) as r:
            if r.status != 206:
                sys.exit(f"the server answers {r.status}, and a part of the file was expected")
            return r.read(), r.headers["Content-Range"]

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.place

    def seek(self, offset, whence=0):
        self.place = {0: 0, 1: self.place, 2: self.size}[whence] + offset
        return self.place

    def read(self, n=-1):
        n = self.size - self.place if n < 0 else min(n, self.size - self.place)
        out = b""
        while len(out) < n:
            i, d = divmod(self.place + len(out), BLOCK)
            if i not in self.blocks:
                self.blocks[i] = self.ask(i * BLOCK, min(self.size, (i + 1) * BLOCK) - 1)[0]
            out += self.blocks[i][d:d + n - len(out)]
        self.place += len(out)
        return out


def rows(text):
    """The rows of a record: time in min with a decimal comma, a tab, the signal as a whole number."""
    for n, line in enumerate(text.splitlines(), 1):
        if line.strip():
            time, signal = line.split("\t")
            yield float(time.replace(",", ".")), int(signal)


def extract(text):
    return "time_min,signal\n" + "".join(f"{t:.5f},{y}\n" for t, y in rows(text))


def area(name):
    """The area from 4.7 to 5.2 min over a straight floor, with numbers between the readings from straight lines."""
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="ascii") as f:
        points = [tuple(map(float, line.split(","))) for line in f.read().split("\n")[1:] if line]
    if len(points) != 1408 or any(b[0] <= a[0] for a, b in zip(points, points[1:])):
        fault(f"{name}: {len(points)} readings, or the times do not grow")

    def at(t):
        for (t1, y1), (t2, y2) in zip(points, points[1:]):
            if t1 <= t <= t2:
                return y1 + (y2 - y1) * (t - t1) / (t2 - t1)

    lo, hi = 4.7, 5.2
    inside = [(lo, at(lo))] + [p for p in points if lo < p[0] < hi] + [(hi, at(hi))]
    whole = sum((b[0] - a[0]) * (a[1] + b[1]) / 2 for a, b in zip(inside, inside[1:]))
    return whole - (hi - lo) * (at(lo) + at(hi)) / 2


def sums():
    """The checksums of SHA256SUMS. A name without a folder is a record of the archive, which stays outside."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="ascii") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    for name, want in sums().items():
        if "/" in name:
            with open(os.path.join(HERE, name), "rb") as g:
                if hashlib.sha256(g.read()).hexdigest() != want:
                    fault(f"{name}: another checksum")
    for name, want in AREAS.items():
        got = area(name)
        print(f"{name}: area from 4.7 to 5.2 min over a straight floor {got:.0f}")
        if abs(got - want) > 60:
            fault(f"{name}: area {got:.0f}, want {want}")


def fetch(folder):
    if os.listdir(folder):
        sys.exit("the folder must be empty")
    archive = zipfile.ZipFile(Far(URL))
    for name, there in RECORDS.items():
        source = archive.read(there)
        got = hashlib.sha256(source).hexdigest()
        if sums().get(os.path.basename(there)) != got:
            fault(f"{there}: the checksum is {got}")
        text = extract(source.decode("ascii"))
        with open(os.path.join(folder, name + ".csv"), "w", encoding="ascii") as f:
            f.write(text)
        kept = os.path.join(HERE, "extract", name + ".csv")
        if not os.path.exists(kept):
            print(name, "is not in extract/ yet")
        elif open(kept, encoding="ascii").read() != text:
            fault(f"{name}: the extract differs from the source")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
