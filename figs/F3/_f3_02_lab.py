"""The simulated run of the home lab of F3, Chapter 2 (lab:usi-own-units): two people, a table in thumbs and a pot in cups.

All numbers are simulated with a fixed seed. The table is 1200 mm and the pot 2750 mL. Each thumb that is laid down scatters by
0.7 mm, and each cup that is filled by 4 mL. Each number that the text prints for the run is checked here with an `assert`.
"""

from random import Random

TABLE, POT, WATER = 1200.0, 2750.0, 0.998                # mm, mL, g/mL at 20 degrees
THUMB, CUP, PAN = {"A": 20.4, "B": 17.9}, {"A": 232.0, "B": 318.0}, {"A": 341, "B": 396}          # mm, mL, g of the empty cup
S_THUMB, S_CUP = 0.7, 4.0                                # mm and mL, one standard deviation


def count(r, total, unit, s):
    """How many units go into total, to a tenth, when each one scatters by s."""
    place, n = 0.0, 0
    while True:
        x = r.gauss(unit, s)
        if place + x > total:
            return round(n + (total - place) / unit, 1)
        place += x
        n += 1


_r = Random(2026)
RUN = {}
for _k in "AB":
    _thumbs = [count(_r, TABLE, THUMB[_k], S_THUMB) for _ in range(3)]
    _one = round(_r.gauss(THUMB[_k], S_THUMB))
    _ten = round(sum(_r.gauss(THUMB[_k], S_THUMB) for _ in range(10)))
    _cups = count(_r, POT, CUP[_k], S_CUP)
    _full = [PAN[_k] + round(_r.gauss(CUP[_k], S_CUP) * WATER) for _ in range(3)]
    RUN[_k] = {"thumbs": _thumbs, "one": _one, "ten": _ten, "cups": _cups, "full": _full}
assert RUN["A"] == {"thumbs": [59.0, 59.2, 58.8], "one": 20, "ten": 201, "cups": 11.8, "full": [569, 573, 571]}
assert RUN["B"] == {"thumbs": [67.1, 67.1, 66.6], "one": 16, "ten": 180, "cups": 8.7, "full": [706, 712, 712]}


def mean(v):
    return sum(v) / len(v)


ONE = {k: mean(v["thumbs"]) * v["one"] / 10 for k, v in RUN.items()}                     # cm, by one thumb
TEN = {k: mean(v["thumbs"]) * v["ten"] / 100 for k, v in RUN.items()}                    # cm, by ten thumbs
MASS = {k: mean(v["full"]) - PAN[k] for k, v in RUN.items()}                             # g of water in one cup
VOLUME = {k: v["cups"] * MASS[k] / WATER for k, v in RUN.items()}                        # mL in the pot
assert [f"{ONE[k]:.1f} {TEN[k]:.1f} {MASS[k]:.0f} {10 * round(VOLUME[k] / 10)}" for k in "AB"] == ["118.0 118.6 230 2720", "107.1 120.5 314 2740"]
