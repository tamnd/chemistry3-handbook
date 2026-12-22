"""The simulated numbers for the labs of F2, Chapter 9: six paper strips, and ten plates of one reaction."""

import math
import random
import statistics as st

# --- six strips: three in water and three in water with salt. The heights, the spread and the reading are assumptions.
TRUE = {"water": (0.74, 0.52), "salt": (0.60, 0.50)}      # blue and yellow, made up
STRIP, COLOUR, READING = 0.035, 0.012, 0.5                 # spread from strip to strip, of one colour more, and of a length in mm


def strips(seed=9):
    """For each strip: the liquid, the way of the front, of the blue and of the yellow, each read to half a millimetre."""
    rng = random.Random(seed)
    out = []
    for liquid, pair in TRUE.items():
        for _ in range(3):
            front = rng.uniform(47, 56)
            shift = rng.gauss(0, STRIP)
            ways = [front * (r + shift + rng.gauss(0, COLOUR)) for r in pair]
            out.append((liquid, *(round(2 * (w + rng.gauss(0, READING))) / 2 for w in (front, *ways))))
    return out


def ratios():
    """liquid -> ([blue], [yellow]), rounded to two digits as on the page."""
    out = {}
    for liquid, front, blue, yellow in strips():
        a, b = out.setdefault(liquid, ([], []))
        a.append(round(blue / front, 2))
        b.append(round(yellow / front, 2))
    return out


# --- ten plates of one flask: S goes to X, and X goes to P
K1, K2 = 0.030, 0.050                                      # per minute, made up
EYE = 0.5                                                  # micrograms that this eye still sees, as in the text
TIMES = (0, 5, 15, 30, 45, 60, 80, 100, 130, 180)
DOSE = (10, 12, 8, 10, 13, 7, 5, 14, 9, 11)                # micrograms that the glass tube left on each plate
ORDER = "FBIDHAJCGE"                                       # the letter of each plate, in the order of the time
HEIGHT = {"S": 0.66, "X": 0.42, "P": 0.20}


def shares(t):
    s = math.exp(-K1 * t)
    x = K1 / (K2 - K1) * (math.exp(-K1 * t) - math.exp(-K2 * t))
    return {"S": s, "X": x, "P": 1 - s - x}


def plates():
    """letter -> (time, dose, {spot: micrograms}, factor by which this plate climbs higher or lower)."""
    rng = random.Random(4)
    return {a: (t, d, {k: v * d for k, v in shares(t).items()}, 1 + rng.uniform(-0.07, 0.07))
            for a, t, d in zip(ORDER, TIMES, DOSE, strict=True)}


if __name__ == "__main__":
    for r in strips():
        print(r)
    for liquid, pair in ratios().items():
        for name, v in zip(("blue", "yellow"), pair, strict=True):
            print(liquid, name, v, round(st.mean(v), 3), "range", round(max(v) - min(v), 2))
    for a, (t, d, m, f) in plates().items():
        print(a, t, d, {k: (round(100 * v / d, 1), round(v, 2), v >= EYE) for k, v in m.items()}, round(f, 3))
