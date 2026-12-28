"""Make the three loops of the data lab of M3 Chapter 8 and the loop of one of its problems, and check them.

Nothing is fetched here: all numbers are invented. Each loop is drawn with one formula. On the way down the answer is
J = Js tanh((H + Hc) / w), and on the way up it is J = Js tanh((H - Hc) / w). J stands for the magnetization times the magnetic
constant, in tesla. The area between the two ways, without an end, is exactly 4 Js Hc.

usage:
  python3 -I fetch.py --check   make all again and compare it with the files of extract/
  python3 -I fetch.py --write   the same, and write the files of extract/

Date of the first run: 2026-12-28.
"""

import csv
import io
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
MU0 = 1.25663706e-6                                       # T m/A
# height in T, coercivity, width of the slope and end of the drawn field in A/m, one square of the net in A/m and in T
LOOPS = {"P": (1.70, 15.0, 30.0, 100.0, 10.0, 0.5), "Q": (1.25, 900e3, 150e3, 1500e3, 200e3, 0.5),
         "R": (0.42, 240e3, 60e3, 500e3, 100e3, 0.2), "problem": (1.50, 50.0, 40.0, 200.0, 20.0, 0.5)}
WANTED = {"P": (0.786, 102.0, 20), "Q": (1.25, 4.50e6, 45), "R": (0.42, 403.2e3, 20), "problem": (1.272, 300.0, 30)}      # as printed or behind the print


def down(h, js, hc, w):
    return js * math.tanh((h + hc) / w)


def up(h, js, hc, w):
    return js * math.tanh((h - hc) / w)


def strips(js, hc, w, end, n=20000):
    """The area between the two ways, added up from thin strips between -end and end."""
    d = 2 * end / n
    return sum(down(-end + (i + 0.5) * d, js, hc, w) - up(-end + (i + 0.5) * d, js, hc, w) for i in range(n)) * d


def table(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def make():
    curves, numbers, faults = [("loop", "field_A_m", "down_T", "up_T")], [("loop", "remanence_T", "coercivity_A_m", "square_J_m3", "squares", "heat_J_m3", "limit_J_m3")], []
    for k, (js, hc, w, end, sh, sj) in LOOPS.items():
        for i in range(81):
            h = -end + 2 * end * i / 80
            curves.append((k, f"{h:.6g}", f"{down(h, js, hc, w):.4f}", f"{up(h, js, hc, w):.4f}"))
        br, exact, thin = down(0, js, hc, w), 4 * js * hc, strips(js, hc, w, end)
        if abs(thin - exact) > 0.02 * exact:
            faults.append(f"loop {k}: strips give {thin:.4g} and the formula {exact:.4g}")
        found = (br, exact, round(exact / (sh * sj)))
        if any(abs(a - b) > 0.0051 * abs(b) for a, b in zip(found, WANTED[k])):
            faults.append(f"loop {k}: {found} in place of {WANTED[k]}")
        numbers.append((k, f"{br:.3f}", f"{hc:.6g}", f"{sh * sj:.6g}", f"{exact / (sh * sj):.1f}", f"{exact:.6g}", f"{br**2 / 4 / MU0:.4g}"))
    return {"loops.csv": table(curves), "numbers.csv": table(numbers)}, faults


def main():
    files, faults = make()
    for name, text in files.items():
        path = HERE / "extract" / name
        if "--write" in sys.argv:
            path.write_text(text)
        elif not path.exists() or path.read_text() != text:
            faults.append(f"{name} is not what the program makes")
    print("\n".join(faults) or "all numbers agree")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
