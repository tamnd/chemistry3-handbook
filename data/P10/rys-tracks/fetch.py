"""Lengths of six tracks on a photograph of a cloud chamber.

The corners were read by eye from photos/cloud-chamber-tracks.jpg, 1294 by 724 pixels. The program
adds up the pieces and writes them beside the names that the author of the photograph gave. The
picture is seen at a slant, so the lengths are lengths on the picture and not on the floor.

    python3 fetch.py
"""
import csv
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRACKS = {'A':[(190,588),(219,706)],'B':[(262,527),(1002,432),(1290,400)],'C':[(812,40),(808,82),(782,75),(775,115),(760,150),(764,285)],'D':[(928,188),(1290,302)],'E':[(330,55),(470,118),(505,155),(550,188)],'F':[(615,540),(590,663)]}
NAMES = {
    "A": "alpha",
    "B": "proton with delta rays (electrons)",
    "C": "low energy electrons",
    "D": "high energy electrons or muons",
    "E": "",
    "F": "",
}


def length(points):
    return sum(math.dist(a, b) for a, b in zip(points, points[1:]))


def main():
    first = length(TRACKS["A"])
    (HERE / "extract").mkdir(exist_ok=True)
    with open(HERE / "extract" / "tracks.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["track", "length_px", "length_over_A", "name_by_the_author"])
        for name, points in TRACKS.items():
            w.writerow([name, round(length(points)), f"{length(points) / first:.1f}", NAMES[name]])


if __name__ == "__main__":
    main()
