"""Shared by the figures of I2, Chapter 1: formulas, the four salts and their colours, the chain of Jørgensen with its loose and tight
ends, the axis of the needle, and the readings of 1893 from data/I2/werner-1893.

    chain(c, 1.0, 2.0, "Co", ("Cl", "Cl", "Cl"), (1, 1, 4))      # arms up, down and to the right with 1, 1 and 4 ammonia
    needle_axis(c, 0.8, 12.6, 1.2)                                # an axis of the molar conductivity; gives the place of a value

In a chain a loose acid group is brown and a tight one is blue, and the ammonia is grey, so that only two colours carry a meaning. The
colours of the salts are drawn after words, not measured. Run the file to check it.
"""

import csv
import math
import random
import re
from pathlib import Path

from _i2 import DISC, INSIDE, OUTSIDE, page, tint

DATA = Path(__file__).resolve().parents[2] / "data/I2/werner-1893/extract"
AMMONIA = "#64748B"
COBALT, PLATINUM = "#1D4ED8", "#B45309"              # the salts of the two metals on an axis; the formula says it too
YELLOW, ROSE, PURPLE, GREEN = "#EAA915", "#E88AA6", "#8A3B86", "#3E9B5C"
# old name, colour in words, colour, ammonia, water, formula of 1890, formula of today, chloride that silver finds at once
FOUR = (("luteo", "yellow", YELLOW, 6, 0, "CoCl3.6NH3", "[Co(NH3)6]Cl3", 3),
        ("roseo", "rose", ROSE, 5, 1, "CoCl3.5NH3.H2O", "[Co(NH3)5(H2O)]Cl3", 3),
        ("purpureo", "purple", PURPLE, 5, 0, "CoCl3.5NH3", "[CoCl(NH3)5]Cl2", 2),
        ("praseo", "green", GREEN, 4, 0, "CoCl3.4NH3", "[CoCl2(NH3)4]Cl", 1))
UNIT = r"$\mu$, in the unit of 1893"
TWO, THREE, FOUR_IONS, FIVE = (94.0, 112.0), (222.0, 273.0), (394.0, 433.0), (514.0, 532.0)      # where the salts stand in 1000 litres
BANDS = ((0, (0.0, 12.0)), (2, TWO), (3, THREE), (4, FOUR_IONS), (5, FIVE))


def tex(formula, charge=""):
    """[Co(NH3)6]Cl3 as math. A number after a letter or a bracket goes down, a point becomes the raised one."""
    front, body = re.match(r"(cis-|trans-)?(.*)", formula).groups()
    body = re.sub(r"(?<=[A-Za-z)\]])(\d+)", r"_{\1}", body).replace(".", r"\cdot ")
    return (rf"\mathit{{{front[:-1]}}}\text{{-}}" if front else "") + r"\mathrm{" + body + "}" + (f"^{{{charge}}}" if charge else "")


def f(formula, charge=""):
    return f"${tex(formula, charge)}$"


def panel(c, x0, y0, x1, y1, title="", bold=False, fill=None):
    c.rounded_rect(x0, y0, x1, y1, 0.12, color="light", width=1.0, fill=fill)
    if title:
        c.text(((x0 + x1) / 2, y1 - 0.35), rf"\textbf{{{title}}}" if bold else title, color="ink" if bold else "muted", gap=0)


def ball(c, p, words, hue, r=0.33, charge="", size="footnotesize"):
    """A tinted ball with its letters. words is a formula."""
    c.circle(p, r, fill=tint(hue, 0.76), color=hue, width=1.1)
    if words:
        c.label(p, tex(words, charge), pos="center", size=size, tick=True, gap=0)


def metal(c, p, words, r=0.34):
    c.circle(p, r, fill=DISC, width=1.2)
    if words:
        c.label(p, tex(words), pos="center", size="footnotesize", tick=True, gap=0)


def bond(c, p, q, a, b, width=1.4, dash="solid"):
    d = math.dist(p, q)
    u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
    c.segment((p[0] + a * u[0], p[1] + a * u[1]), (q[0] - b * u[0], q[1] - b * u[1]), width=width, dash=dash)


UP, DOWN, RIGHT_ARM, UP2, DOWN2 = (0, 1), (0, -1), (1, 0), (-0.72, 0.72), (-0.72, -0.72)


def chain(c, x, y, m, ends, arms, ways=(UP, DOWN, RIGHT_ARM), step=0.9, r=0.33, rm=0.34, mark=True):
    """The metal m at (x, y) with one arm for each end: arms says how many ammonia stand between. Gives the places of the ends. An end
    after an ammonia is loose, one on the metal is tight."""
    out = []
    for end, n, way in zip(ends, arms, ways, strict=True):
        at = [(x, y)] + [(x + step * (k + 1) * way[0], y + step * (k + 1) * way[1]) for k in range(n + 1)]
        for k, (p, q) in enumerate(zip(at, at[1:], strict=False)):
            bond(c, p, q, rm if k == 0 else r, r)
        for p in at[1:-1]:
            ball(c, p, "NH3", AMMONIA, r)
        ball(c, at[-1], end, (OUTSIDE if n else INSIDE) if mark else AMMONIA, r)
        out.append(at[-1])
    metal(c, (x, y), m, rm)
    return out


def loose(arms):
    """The acid groups that the chain lets go: one for each arm with ammonia."""
    return sum(n > 0 for n in arms)


def bracket_ions(metal_charge, acid, ammonia, water=0):
    """The ions that the bracket foretells for six places: what finds no place inside is outside. acid is the number of acid groups with
    one charge each that the formula has; a negative bracket has potassium outside."""
    inside = min(acid, 6 - ammonia - water)
    outside = acid - inside
    charge = metal_charge - inside
    return 1 + outside if charge > 0 else 0 if charge == 0 else 1 - charge


def crystals(c, x0, x1, y0, n, colour, seed=1, s=0.2, slope=1):
    """A heap of drawn crystals between x0 and x1 on the floor y0. Each row has slope crystals less than the one below it."""
    rnd = random.Random(seed)
    edge = {YELLOW: "#8A5A00", ROSE: "#9B3A58", PURPLE: "#4A1A48", GREEN: "#1D5A32"}.get(colour, "ink")
    row, k = 0, 0
    wide = x1 - x0
    while k < n:
        fit = max(1, int(wide / (1.35 * s)) - slope * row)
        for i in range(fit):
            if k >= n:
                break
            u = (x0 + x1) / 2 + (i - (fit - 1) / 2) * 1.35 * s + rnd.uniform(-0.1, 0.1) * s
            v = y0 + s * 0.62 + row * 0.95 * s
            a = rnd.uniform(0, 360)
            pts = [(u + s * g * math.cos(math.radians(a + t)), v + 0.8 * s * g * math.sin(math.radians(a + t)))
                   for t, g in ((0, 0.95), (65, 0.72), (120, 0.8), (180, 0.95), (240, 0.72), (300, 0.8))]
            pts = [(px, max(py, y0 + 0.01)) for px, py in pts]
            c.polygon(pts, fill=tint(colour, rnd.choice((0.0, 0.14, 0.28))), color=edge, width=0.5)
            k += 1
        row += 1


def needle_axis(c, x0, x1, y, hi=560, step=100, title=UNIT, title_at=None):
    """The axis of the molar conductivity from 0 to hi. Gives the function from a value to its place."""
    def at(v):
        return x0 + (x1 - x0) * v / hi
    c.arrow((x0, y), (x1 + 0.2, y), width=1.0)
    for v in range(0, int(hi) + 1, step):
        c.tick((at(v), y), (0, 1))
        c.label((at(v), y), str(v), pos="below", size="footnotesize", gap=3, tick=True)
    if title:
        c.text(title_at or ((x0 + x1) / 2, y - 0.85), title, gap=0)
    return at


def bands(c, at, y0, y1, words=True):
    """The five groups as grey fields over an axis, with the number of ions above each."""
    for n, (a, b) in BANDS:
        c.polygon([(at(a), y0), (at(b), y0), (at(b), y1), (at(a), y1)], fill="#E2E8F0", color=None, width=0)
        if words:
            c.text(((at(a) + at(b)) / 2, y1 + 0.25), rf"\strut {n if n else 'no'} ions", gap=0, color="muted")


def rows(c, at, salts, y1, step=0.5, side=290):
    """One row for each salt from y1 down: a dot at its value and its formula beside it, on the left when the value is above side.
    salts has (formula, value, words after the formula, colour)."""
    for k, (formula, v, words, hue) in enumerate(salts):
        y = y1 - k * step
        c.circle((at(v), y), 0.1, fill=hue, color=hue, width=0.6)
        c.text((at(v) + (-0.22 if v > side else 0.22), y), f(formula) + words, pos="left" if v > side else "right", gap=0, color=hue)


def group(v):
    """The number of ions of the group in which a value in 1000 litres lies."""
    return next(n for n, (a, b) in BANDS if a <= v <= b)


def strew(sizes, x0, y0, x1, y1, seed=1, gap=0.06):
    """Places for balls of these radii in a box so that none touches another one, always the same for one seed."""
    rnd = random.Random(seed)
    for _ in range(400):
        out = []
        for r in sizes:
            for _ in range(300):
                p = (rnd.uniform(x0 + r, x1 - r), rnd.uniform(y0 + r, y1 - r))
                if all(math.dist(p, q) > r + s + gap for q, s in out):
                    out.append((p, r))
                    break
            else:
                break
        if len(out) == len(sizes):
            return [p for p, _ in out]
    raise ValueError("no room for these balls")


def turned(p, turn, tilt):
    """A point in space after a turn about the upright axis and a tilt toward the reader, in degrees: right, up, near. As chbSpace.view."""
    a, b = math.radians(turn), math.radians(tilt)
    x, z = p[0] * math.cos(a) + p[2] * math.sin(a), p[2] * math.cos(a) - p[0] * math.sin(a)
    return x, p[1] * math.cos(b) - z * math.sin(b), p[1] * math.sin(b) + z * math.cos(b)


def model(c, o, centre_word, atoms, turn, tilt, scale, hue, rm=0.36, r=0.33):
    """A metal with its neighbours in space, drawn from the back to the front. atoms has (word, place in pm). A stick to a neighbour that
    is further away than the metal is thin. Gives the places on the page in the order of atoms."""
    at = [turned(p, turn, tilt) for _, p in atoms]
    spot = [(o[0] + scale * x * (1 + z / 2400), o[1] + scale * y * (1 + z / 2400)) for x, y, z in at]
    order = sorted(range(len(atoms)), key=lambda k: at[k][2])

    def one(k):
        size = r * (1 + at[k][2] / 1000)
        flat = math.dist(o, spot[k])
        if flat > rm + size:
            bond(c, o, spot[k], rm if at[k][2] < 0 else 0.6 * rm, size, width=2.6 if at[k][2] > -20 else 1.5)
        c.circle(spot[k], size, fill=tint(hue, 0.55 if at[k][2] > -20 else 0.8), color=hue, width=1.2)
        c.label(spot[k], tex(atoms[k][0]), pos="center", size="footnotesize", tick=True, gap=0)
    for k in order:
        if at[k][2] < 0:
            one(k)
    metal(c, o, centre_word, rm)
    for k in order:
        if at[k][2] >= 0:
            one(k)
    return spot


def readings():
    """{(name in the paper, state): {litres: mean}} and {name: ((minutes, value), ...)}."""
    still, moving = {}, {}
    with open(DATA / "dilution.csv", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            still.setdefault((row["name_in_the_paper"], row["state"]), {})[int(row["litres"])] = float(row["mean"])
    with open(DATA / "with-time.csv", encoding="utf-8") as file:
        for row in csv.DictReader(file):
            moving.setdefault(row["name_in_the_paper"], []).append((int(row["minutes"]), float(row["mu"])))
    return still, moving


def value(name, litres=1000, state=""):
    return readings()[0][name, state][litres]


def check():
    from _i2_numbers import SALTS
    known = {k: v for k, _, v, _ in SALTS}
    pairs = {"Luteokobaltbromid": "[Co(NH3)6]Br3", "Bromopurpureokobaltbromid": "[CoBr(NH3)5]Br2", "Xanthokobaltbromid": "[Co(NO2)(NH3)5]Br2",
             "Chlorid der Base von Drechsel": "[Pt(NH3)6]Cl4", "Platodiamminchlorid": "[Pt(NH3)4]Cl2", "Kaliumplatochlorid": "K2[PtCl4]"}
    for german, formula in pairs.items():
        assert abs(value(german) - known[formula]) < 0.051, german
    assert [loose((1, 1, 4)), loose((0, 1, 4)), loose((0, 0, 4)), loose((0, 0, 3))] == [3, 2, 1, 1]
    assert [bracket_ions(4, 4, n) for n in (6, 5, 4, 3, 2)] == [5, 4, 3, 2, 0]
    assert [bracket_ions(4, 5, 1), bracket_ions(4, 6, 0)] == [2, 3]
    for _, _, _, n, water, old, _, silver in FOUR:
        assert bracket_ions(3, 3, n, water) == silver + 1 and (f"{n}NH3" in old)
    print("Chapter 1 of I2: checked")


__all__ = ["AMMONIA", "BANDS", "COBALT", "DOWN", "DOWN2", "FIVE", "FOUR", "FOUR_IONS", "GREEN", "INSIDE", "OUTSIDE", "PLATINUM", "PURPLE",
           "RIGHT_ARM", "ROSE", "THREE", "TWO", "UNIT", "UP", "UP2", "YELLOW", "ball", "bands", "bond", "bracket_ions", "chain", "check",
           "crystals", "f", "group", "loose", "metal", "model", "needle_axis", "page", "panel", "readings", "rows", "strew", "tex",
           "tint", "turned", "value"]

if __name__ == "__main__":
    check()
