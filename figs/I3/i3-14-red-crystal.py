"""I3, Chapter 14: a bond in a red crystal. fig:cbl-opening, fig:cbl-hodgkin, fig:cbl-in-space, fig:cbl-neighbours, fig:cbl-check-count."""

import cmath
import math

import numpy as np
from _i3 import CARBON, DISC, EDGE, METAL, NITROGEN, OXYGEN, PHOSPHINE, SHORE, bold, ce, page, say, sheet
from _i3_14 import HOT, cobalt, heart, space
from _i3_14_places import COBALAMIN, TIES
from _i3_complex import seen

from chb.figlib import FULL, figure, tint
from chb.figlib.physics import contour


@figure("i3-14-opening-one-bond", size=(FULL, 3.1), aspect="auto", kind="structure",
        alt="A large molecule of nearly a hundred atoms, all in light grey: a flat ring in the middle, long chains round it, and a loop that goes round below. In the middle a cobalt atom, "
            "and from it a short thick red line goes up to one carbon atom.")
def opening(c):
    page(c, FULL, 3.1)
    pale, line = "#E2E8F0", "#A9B4C2"

    def ball(k):
        if k == 0:
            return 0.27, DISC, EDGE, "Co"
        if k == 91:
            return 0.17, tint(HOT, 0.55), HOT, ""
        return 0.09, pale, line, ""

    spot = space(c, (6.3, 4.33), [a[1:] for a in COBALAMIN], TIES, 62, 12, 0.49, ball, lambda i, j: (HOT, 4.5) if (i, j) == (0, 91) else (line, 1.5))
    x, y = spot[91]
    c.segment((x, y + 0.28), (x, 7.0), color=HOT, width=0.8)
    say(c, x, 7.35, "the bond from cobalt to carbon", size="small", color=HOT)


# --- a flat molecule in a box, its spots and its maps

BOX, SHARP = 13.0, 0.9                                                  # angstroms: the side of the box, the finest detail
ELECTRONS = {"Co": 27, "N": 7, "C": 6}


def flat():
    """The ring of the crystal pressed into a plane, with its place in the box in parts of the side."""
    atoms, _, _ = heart(base=False)
    return [(kind, (p[0] / BOX + 0.46) % 1, (p[1] / BOX + 0.55) % 1) for kind, p in atoms[:24]]


def waves(atoms, top):
    out = {}
    for h in range(-top, top + 1):
        for k in range(-top, top + 1):
            s = math.hypot(h, k) / BOX
            if 0 < s <= 1 / SHARP:
                out[h, k] = sum(ELECTRONS[a] * math.exp(-1.5 * s * s) * cmath.exp(2j * math.pi * (h * x + k * y)) for a, x, y in atoms)
    return out


def density(f, x, y):
    return sum((v * np.exp(-2j * np.pi * (h * x + k * y))).real for (h, k), v in f.items()) / BOX ** 2


@figure("i3-14-hodgkin-and-the-maps", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Four pictures in a row with arrows between them. A field of dark spots of different size. A map with blurred lines round one high hill and a few low ones. A map with sharp round "
            "hills at the corners of a ring. The ring with its atoms and cobalt in the middle.")
def maps(c):
    page(c, FULL, 1.75)
    atoms = flat()
    full = waves(atoms, 14)
    heavy = waves([a for a in atoms if a[0] in ("Co", "N")], 14)
    side, gap = 2.75, 0.8
    names = ("spots on a film", "a first map", "a better map", "the atoms")
    for n, name in enumerate(names):
        x0, y0 = 0.05 + n * (side + gap), 0.75
        c.rounded_rect(x0, y0, x0 + side, y0 + side, 0.02, color=SHORE, width=0.9, fill="white")
        say(c, x0 + side / 2, 0.35, name, size="footnotesize")
        if n < 3:
            c.arrow((x0 + side + 0.15, y0 + side / 2), (x0 + side + gap - 0.15, y0 + side / 2), color="ink", width=1.2)
        put = lambda x, y, x0=x0, y0=y0: (x0 + side * x, y0 + side * y)
        if n == 0:
            most = max(abs(v) for v in full.values())
            for (h, k), v in full.items():
                r = 0.115 * (abs(v) / most) ** 0.75
                if abs(h) < 12 and abs(k) < 12 and r > 0.012:
                    c.circle(put(0.5 + 0.04 * h, 0.5 + 0.04 * k), r, fill=EDGE, color=None)
        elif n < 3:
            if n == 1:                                                  # the true strengths, the swing from cobalt and nitrogen, coarse detail only
                f = {q: abs(v) * heavy[q] / (abs(heavy[q]) or 1) for q, v in full.items() if math.hypot(*q) / BOX < 1 / 1.9}
            else:
                f = full
            g = np.linspace(0.02, 0.98, 91)
            xx, yy = np.meshgrid(g, g)
            z = density(f, xx, yy)
            cell = lambda u: round((u - 0.02) / 0.96 * 90)
            for lev, hue in zip((0.11, 0.2, 0.32, 0.6), ("#7FA3D9", "#4C78C4", "#1D4ED8", "#12307F"), strict=True):
                for line in contour(lambda x, y, z=z: z[cell(y), cell(x)], (0.02, 0.98, 0.02, 0.98), lev * z.max(), 90):
                    if len(line) > 6:
                        c.path([put(*p) for p in line[::2]] + [put(*line[-1])], color=hue, width=0.9)
        else:
            mol, ties, _ = heart(base=False)
            spots = [put(x, y) for _, x, y in atoms]
            for i, j in ties:
                if i < 24 and j < 24:
                    c.segment(spots[i], spots[j], color=CARBON, width=1.3)
            for k, (kind, _) in enumerate(mol[:24]):
                hue = {"Co": EDGE, "N": NITROGEN, "C": CARBON}[kind]
                c.circle(spots[k], {"Co": 0.17, "N": 0.095, "C": 0.075}[kind], fill=DISC if k == 0 else tint(hue, 0.55), color=hue, width=0.9)


HUES = {"C": CARBON, "N": NITROGEN, "O": OXYGEN, "P": PHOSPHINE}


@figure("i3-14-methylcobalamin-in-space", size=(FULL, 2.6), aspect="auto", kind="molecule-3d",
        alt="A cobalt atom in the middle of a flat ring of carbon atoms, held by four blue nitrogen atoms. A red line goes up to one carbon atom, the methyl group. A grey line goes down to a "
            "nitrogen atom of a flat double ring, the base.")
def in_space(c):
    page(c, FULL, 2.6)
    atoms, ties, names = heart()

    def ball(k):
        kind = atoms[k][0]
        if k == 0:
            return 0.36, DISC, EDGE, "Co"
        if names[k] == "C1ME":
            return 0.21, tint(HOT, 0.55), HOT, ""
        return {"N": 0.18, "C": 0.14}[kind], tint(HUES[kind], 0.6), HUES[kind], ""

    spot = space(c, (5.2, 3.95), atoms, ties, 35, 17, 0.62, ball,
                 lambda i, j: (HOT, 4.5) if i == 0 and names[j] == "C1ME" else (METAL, 2.6) if i == 0 else ("#8593A5", 2.4))
    place = dict(zip(names, spot, strict=True))
    for who, words, y in (("C1ME", "the methyl group", 5.9), ("N23", "the ring, with four nitrogen atoms", 4.1), ("NB3", "the base", 2.0)):
        p = place[who]
        c.segment((p[0] + 0.28, p[1]), (8.35, y), color=SHORE, width=0.8)
        say(c, 8.45, y, words, pos="right", size="small")


@figure("i3-14-six-neighbours-of-cobalt", size=(FULL, 2.45), aspect="auto", kind="structure",
        alt="Cobalt with six neighbours. Four nitrogen atoms in a flat ring at 187.4, 187.7, 191.8 and 192.1 picometres, a methyl group above at 197.9 and a nitrogen atom of the base below at "
            "216.3. Beside it a count card: cobalt 9, ring 7, base 2, methyl group 1, charge minus 1, total 18.")
def neighbours(c):
    page(c, FULL, 2.45)
    o = (3.6, 3.1)
    ring = [(o[0] + 2.0 * math.cos(math.radians(a)), o[1] + 0.95 * math.sin(math.radians(a))) for a in (30, 150, 210, 330)]
    c.polygon([(o[0] + 2.35 * math.cos(math.radians(a)), o[1] + 1.14 * math.sin(math.radians(a))) for a in range(0, 360, 8)], fill=tint(NITROGEN, 0.9), color=tint(NITROGEN, 0.4), width=1.6)
    up, down = (o[0], o[1] + 2.35), (o[0], o[1] - 2.55)
    c.segment(o, up, color=HOT, width=3.6)
    c.segment(o, down, color=METAL, width=2.4)
    for p, words, far in zip(ring, ("187.4", "187.7", "192.1", "191.8"), (0.52, 0.52, 0.52, 0.52), strict=True):
        c.segment(o, p, color=METAL, width=2.2)
        c.circle(p, 0.27, fill=tint(NITROGEN, 0.62), color=NITROGEN, width=1.1)
        say(c, *p, "N", size="footnotesize")
        m = (o[0] + far * (p[0] - o[0]), o[1] + far * (p[1] - o[1]) + (0.25 if p[1] > o[1] else -0.27))
        say(c, *m, words, size="footnotesize")
    c.circle(o, 0.38, fill=DISC, color=EDGE, width=1.2)
    say(c, *o, "Co", size="small")
    c.circle(up, 0.33, fill=tint(CARBON, 0.62), color=CARBON, width=1.1)
    say(c, *up, ce("CH3"), size="scriptsize")
    c.circle(down, 0.29, fill=tint(NITROGEN, 0.62), color=NITROGEN, width=1.1)
    say(c, *down, "N", size="footnotesize")
    say(c, up[0] + 0.15, up[1] - 0.72, "197.9", pos="right", size="footnotesize")
    say(c, down[0] + 0.15, down[1] + 0.75, "216.3", pos="right", size="footnotesize")
    say(c, up[0] + 0.45, up[1], "above", pos="right", size="footnotesize", color="mutedtext")
    say(c, down[0] + 0.45, down[1], "the base below", pos="right", size="footnotesize", color="mutedtext")
    say(c, 0.05, 0.3, "in pm", pos="right", size="footnotesize", color="mutedtext")
    sheet(c, 8.0, 5.0, "count for the centre", (("cobalt, group 9", "9"), ("the ring", "7"), ("the base", "2"), ("the methyl group", "1"), ("charge $1+$", "$-1$")), w=4.8, total="18")


@figure("i3-14-check-count-cobalt", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="Four forms of cobalt with a flat ring drawn as a bar. First with a methyl group above and a base below, charge 1+. A with water above and the base below, charge 2+. B with an empty "
            "place above and the base below, charge 1+. C with empty places above and below, no charge.")
def count(c):
    page(c, FULL, 1.75)
    for k, (name, top, base, charge) in enumerate((("methyl form", "CH3", True, "$1+$"), ("A", "OH2", True, "$2+$"), ("B", "empty", True, "$1+$"), ("C", "empty", False, "no charge"))):
        x = 1.55 + 3.45 * k
        cobalt(c, x, 2.05, top, base, bond=SHORE if top == "empty" else METAL, dash="dashed" if top == "empty" else "solid")
        if base is False:
            c.segment((x, 1.74), (x, 1.3), color=SHORE, width=1.6, dash="dashed")
        say(c, x, 3.95, bold(name))
        say(c, x, 0.4, charge, size="small")


def check():
    atoms = [a[1:] for a in COBALAMIN]
    assert len(atoms) == 92 and max(abs(v) for a in atoms for v in seen(a[1], 62, 12)[:2]) < 16


if __name__ == "__main__":
    check()
