"""P1, Chapter 7, fig:per-one-card. A sheet folded into eight cards, and card 14 of the lab with its four facts."""

import re
from pathlib import Path

from _p1_07 import ACC, tint

from chb.figlib import FULL, figure

LAB = Path(__file__).resolve().parents[2] / "content/P1-general-chemistry-the-structure-of-matter/07-why-does-the-table-have-this-shape/07-cards-without-names.md"
ROW = re.search(r"^\| 14 \|(.*?)\|(.*?)\|(.*?)\| \$\\ce\{(\w+)\}\$", LAB.read_text(encoding="utf-8"), re.M)
MASS, MELTS, FIRST, OXIDE = (x.strip() for x in ROW.groups())
assert (MASS, MELTS, FIRST, OXIDE) == ("32.06", "388", "10.36", "EO3")
A, B = 29.7, 21.0                                           # cm, a sheet of A4
assert round(A / 4, 1) == 7.4 and B / 2 == 10.5


@figure("p1-07-one-card", size=(FULL, 2.3), kind="drawing",
        alt="Left a sheet of paper with fold lines that make two rows of four cards, 7.4 cm wide and 10.5 cm high; one of them is shaded. Right this card, larger: "
            "14 in the corner, then 32.06 u, 388 K, 10.36 eV and EO3, with a note beside each line: the mass of an atom, the temperature at which "
            "the element melts, the price of the first electron, and the oxide.")
def one_card(c):
    c.fixed = 1.0
    s = 0.155
    w, h = s * A, s * B
    c.polygon([(0, 0), (w, 0), (w, h), (0, h)], fill="white", width=1.2)
    c.polygon([(3 * w / 4, h / 2), (w, h / 2), (w, h), (3 * w / 4, h)], fill=tint(ACC, 0.75), color="none", width=0)
    for k in (1, 2, 3):
        c.segment((k * w / 4, 0), (k * w / 4, h), width=0.8, dash="dashed", color="muted")
    c.segment((0, h / 2), (w, h / 2), width=0.8, dash="dashed", color="muted")
    c.polygon([(0, 0), (w, 0), (w, h), (0, h)], width=1.2)
    c.text((w / 2, -0.12), "one sheet, eight cards", pos="below")
    x, u = 5.75, 3.0
    v = u * B / 2 / (A / 4)
    y = h / 2 - v / 2
    c.arrow((w + 0.25, 3 * h / 4), (x - 0.25, 3 * h / 4), width=1.2, color=ACC)
    c.polygon([(x, y), (x + u, y), (x + u, y + v), (x, y + v)], fill=tint(ACC, 0.9), width=1.2)
    c.text((x + 0.2, y + v - 0.35), "14", pos="right", gap=0, size="large")
    rows = ((f"{MASS} u", "mean mass of an atom"), (f"{MELTS} K", "here it melts"), (f"{FIRST} eV", "price of the first electron"), (None, "highest oxide"))
    for k, (value, note) in enumerate(rows):
        q = y + v - 1.2 - 0.82 * k
        if value:
            c.text((x + u / 2, q), value, pos="center")
        else:
            c.label((x + u / 2, q), r"\mathrm{EO_3}", pos="center")
        c.segment((x + u - 0.45, q), (x + u + 0.3, q), width=0.6, color="muted")
        c.text((x + u + 0.4, q), note, pos="right", gap=0, color="mutedtext")
