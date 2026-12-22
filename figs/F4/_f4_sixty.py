"""Shared by the figures of F4 Chapter 13 with many small drawings: a board of panels, each with the number of its row in
data/F4/f4-names and one skeletal formula. The bond of each drawing is as long as its panel allows."""

from _f4_complex import plain
from _f4_skel import skeleton
from _f4_world import COUNT, MARK, STRUT, tint

from chb.figlib import Canvas, molecules

S = molecules.structure
FILES = {1: "water", 14: "hydrogen-peroxide", 19: "dinitrogen-monoxide", 20: "carbon-dioxide", 25: "butane", 26: "2-methylpropane",
         27: "2-2-4-trimethylpentane", 28: "ethene", 29: "ethanol", 30: "propan-2-ol", 31: "glycerol", 32: "menthol-1r2s5r",
         33: "ethanoic-acid", 34: "citric-acid", 35: "lactic-acid", 36: "stearic-acid", 37: "ethyl-acetate", 38: "acetone",
         39: "vanillin", 40: "cinnamaldehyde", 41: "limonene-r", 42: "carvone-r", 43: "carvone-s", 44: "toluene", 45: "naphthalene",
         46: "benzoate", 47: "salicylic-acid", 48: "aspirin", 49: "paracetamol", 50: "ibuprofen", 51: "caffeine", 52: "theobromine",
         53: "nicotinic-acid", 54: "beta-d-glucose", 55: "sucrose", 56: "ascorbic-acid", 57: "alanine-l", 58: "glutamate-l",
         59: "retinol", 60: "urea"}
SODIUM = (46, 58)


def fitted(c, name, p, w, h, most=0.7, **kw):
    """The skeletal formula of a record with its middle at p, inside a field w wide and h high."""
    bond = most
    while True:
        b = skeleton(Canvas(), S(f"structures/{name}.yaml"), (0, 0), bond, **kw).box
        if (b[2] - b[0] <= w and b[3] - b[1] <= h) or bond < 0.27:
            break
        bond -= 0.01
    return skeleton(c, S(f"structures/{name}.yaml"), p, bond, **kw)


def cisplatin(c, p, r=0.62):
    """The square of row 21: two chlorides beside each other, and two ammonia molecules."""
    c.label(p, r"\mathrm{Pt}", pos="center")
    for u, v, tex, off in ((-1, 1, r"\mathrm{Cl}", 0.16), (-1, -1, r"\mathrm{Cl}", 0.16), (1, 1, r"\mathrm{NH_3}", 0.3), (1, -1, r"\mathrm{NH_3}", 0.3)):
        q = (p[0] + u * r, p[1] + v * r)
        plain(c, p, q, 0.24, 0.2)
        c.label((q[0] + u * off * 0.6, q[1] + v * 0.03), tex, pos="center", color="#15803D" if u < 0 else "#2563EB")


def board(c, rows, at=(0.1, 0.08), wide=13.26, high=1.6, gap=0.08, colour=COUNT):
    """rows is a list of rows from the top, each a list of (number, width in shares). high is one height or one for each row."""
    highs = [high] * len(rows) if isinstance(high, (int, float)) else list(high)
    for k, row in enumerate(rows):
        y, high = at[1] + sum(highs[k + 1:]) + (len(rows) - 1 - k) * gap, highs[k]
        total, x = sum(w for _, w in row), at[0]
        for n, share in row:
            w = (wide - gap * (len(row) - 1)) * share / total
            c.rounded_rect(x, y, x + w, y + high, 0.1, width=0.8, fill="white", color="muted")
            c.rounded_rect(x, y + high - 0.44, x + 0.52, y + high, 0.1, width=0.8, fill=tint(colour, 0.84), color=colour)
            c.text((x + 0.26, y + high - 0.22), STRUT + str(n), color=colour, size="footnotesize")
            mid = (x + w / 2 + 0.1, y + high / 2)
            if n == 21:
                cisplatin(c, mid)
            elif n in SODIUM:
                c.label((x + 0.42, y + 0.45), r"\mathrm{Na^{+}}", pos="center", color=MARK)
                fitted(c, FILES[n], (mid[0] + 0.2, mid[1]), w - 1.1, high - 0.2)
            else:
                fitted(c, FILES[n], mid, w - 0.75, high - 0.16)
            x += w + gap


__all__ = ["FILES", "S", "board", "cisplatin", "fitted"]
