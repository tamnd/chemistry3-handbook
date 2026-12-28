"""E3, Chapter 3: fats that melt over a range. The solid share as an idea, crystals in oil, a hard fat in oil as a model, four measured fats and an invented problem."""

import csv
from pathlib import Path

from _e3_03 import (BENT, FAT, FAT_LIGHT, FULL, GREY, HOT, INK, STRAIGHT, WATER, Plot, card, figure, head, melt, np, page, rect, tint, words)

ROOT = Path(__file__).resolve().parents[2]
BUTTER = ((0.45, 6, 6.0), (0.35, 15, 5.0), (0.20, 27, 6.0))                       # share, middle, width: drawn as an idea
COCOA = ((0.08, 26, 2.5), (0.22, 31, 2.0), (0.70, 33.6, 1.6))
OLIVE = ((0.2, 5, 3.0), (0.8, -4, 4.0))
OLIVE_INK = "#4D7C0F"


def curve(t, parts):
    return sum(s * melt(t, ((1, m),), w) for s, m, w in parts)


@figure("e3-03-melting-as-a-range", size=(FULL, 2.9), kind="graph",
        alt="The share of the fat that is solid against the temperature from 0 to 45 degrees. Olive oil has little solid at 5 degrees and none above 10. "
            "Butter falls slowly from four fifths at 5 degrees to nothing at 35. Cocoa butter stays solid until 25 degrees and falls steeply between 30 and 35.")
def ranges(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.6, 1.25, 13.1, 6.3), (0, 45), (0, 105))
    p.room(15, 25, "#A8A29E")
    p.axes((0, 10, 20, 30, 40), (0, 25, 50, 75, 100), "temperature (°C)", r"solid share of the fat (\%)")
    t = np.linspace(0, 45, 300)
    for parts, ink in ((OLIVE, OLIVE_INK), (BUTTER, "#CA8A04"), (COCOA, "#5B3A29")):
        p.points(t, 100 * curve(t, parts), ink, 2.6)
    p.text(5.2, 30, "olive oil", OLIVE_INK, "right")
    p.text(12.6, 40, "butter", "#A16207", "left")
    p.text(31.0, 62, "cocoa butter", "#5B3A29", "left")
    p.upright(37, 0, 100, HOT)
    p.text(37.5, 60, "body", HOT, "right")
    p.text(20, 96, "room", GREY)


def crystals(c, x0, y0, x1, y1, n, seed, long=0.62):
    """Small plates of solid fat in a field of liquid fat. Each new plate begins at the side of an old one, so that they touch."""
    g = np.random.default_rng(seed)
    done = [np.array([(x0 + x1) / 2, (y0 + y1) / 2])]
    turns = [0.4]
    k = 0
    while len(done) < n and k < 4000:
        k += 1
        i = g.integers(len(done))
        a = turns[i]
        end = done[i] + g.choice([-1, 1]) * 0.45 * long * np.array([np.cos(a), np.sin(a)])
        b = a + g.uniform(0.5, 1.3) * g.choice([-1, 1])
        q = end + 0.45 * long * np.array([np.cos(b), np.sin(b)])
        if not (x0 + 0.3 < q[0] < x1 - 0.3 and y0 + 0.3 < q[1] < y1 - 0.3) or min(np.linalg.norm(q - d) for d in done) < 0.36:
            continue
        done.append(q)
        turns.append(b)
    for (x, y), a in zip(done, turns):
        u, v = np.array([np.cos(a), np.sin(a)]) * long / 2, np.array([-np.sin(a), np.cos(a)]) * 0.1
        m = np.array([x, y])
        c.polygon([tuple(m - u - v), tuple(m + u - v), tuple(m + u + v), tuple(m - u + v)], fill=FAT, color="white", width=0.5)


@figure("e3-03-sand-in-oil", size=(FULL, 2.2), kind="particles",
        alt="Three fields of yellow liquid fat. At 5 degrees it is full of small solid plates that touch each other. At 20 degrees there are fewer plates, and they still hang together as one net. At 34 degrees only a few loose plates swim in the liquid.")
def sand(c):
    page(c, FULL, 2.2)
    for x, n, seed, t, said in ((0.1, 60, 4, "5 °C", "hard"), (4.65, 24, 11, "20 °C", "gives way to a knife"), (9.2, 0, 0, "34 °C", "runs")):
        rect(c, x, 1.55, x + 4.1, 4.75, FAT_LIGHT, None)
        if n:
            crystals(c, x, 1.55, x + 4.1, 4.75, n, seed)
        else:
            for u, v, a in ((0.9, 2.3, 0.4), (2.2, 4.0, -0.7), (3.3, 2.6, 1.2)):
                m, d, h = np.array([x + u, v]), np.array([np.cos(a), np.sin(a)]) * 0.3, np.array([-np.sin(a), np.cos(a)]) * 0.1
                c.polygon([tuple(m - d - h), tuple(m + d - h), tuple(m + d + h), tuple(m - d + h)], fill=FAT, color="white", width=0.5)
        words(c, x + 2.05, 5.1, t)
        words(c, x + 2.05, 1.05, said, color=GREY)


def left(t, h, t_melt=40.0, heat=120000.0):
    """The solid share of a mixture with the share h of a hard fat, when the liquid can hold exp(...) of it: an ideal solution of a fat that melts at t_melt."""
    hold = np.exp(-heat / 8.314 * (1 / (np.asarray(t, float) + 273.15) - 1 / (t_melt + 273.15)))
    hold = np.minimum(hold, 1.0)
    return np.where(h > hold, (h - hold) / np.maximum(1 - hold, 1e-9), 0.0)


@figure("e3-03-hard-fat-in-oil", size=(FULL, 2.7), kind="graph",
        alt="The solid share against the temperature for a hard fat that melts at 40 degrees, as a pure fat and with oil. The pure fat stays at 100 percent and falls to zero at 40 degrees in one step. "
            "With 60 percent of hard fat the last crystal goes near 37 degrees, with 30 percent near 32 degrees, and with 10 percent near 25 degrees.")
def hard(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 1.25, 13.1, 5.9), (0, 45), (0, 105))
    p.axes((0, 10, 20, 30, 40), (0, 25, 50, 75, 100), "temperature (°C)", r"solid share (\%)")
    t = np.linspace(0, 45, 451)
    p.points([0, 40, 40, 45], [100, 100, 0, 0], INK, 2.2)
    for h, ink, x, y in ((0.6, FAT, 12, 64), (0.3, "#CA8A04", 12, 34), (0.1, BENT, 12, 14.5)):
        p.points(t, 100 * left(t, h), ink, 2.4)
        p.text(x, y, rf"{100 * h:.0f} \% hard fat, the rest oil", ink, "right")
    p.text(12, 92, "hard fat with no oil", INK, "right")


def measured():
    out = {}
    with open(ROOT / "data/E3/solid-share-of-four-fats/extract/solid.csv", encoding="utf-8") as file:
        for r in csv.DictReader(file):
            out.setdefault(r["fat"], []).append((float(r["temperature_C"]), float(r["solid_low_percent"]), float(r["solid_high_percent"])))
    return out


@figure("e3-03-check-butter", size=(FULL, 2.7), kind="graph",
        alt="The solid share of three fats at 20, 25, 30 and 35 degrees. A falls from 65 percent over 39 and 5 to 0. B falls from 25 percent over 17 and 7 to 3. C is at 37, 36, 28 and 6 percent.")
def check(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.6, 1.25, 12.6, 5.9), (18, 37), (0, 75))
    p.axes((20, 25, 30, 35), (0, 25, 50, 75), "temperature (°C)", r"solid share (\%)")
    s = measured()
    for name, letter, ink, dash in (("MF1", "A", "#5B3A29", "solid"), ("MF4", "B", OLIVE_INK, "dashed"), ("MF3", "C", "#B45309", "solid")):
        t, y = [v[0] for v in s[name]], [v[1] for v in s[name]]
        p.points(t, y, ink, 1.4, dash)
        p.dots(t, y, 2.6, ink)
        p.text(19.2, y[0], letter, ink)
