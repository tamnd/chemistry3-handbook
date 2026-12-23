"""O1, Chapter 1, fig:car-jar-train. One milligram of each form of the alkanes with 10, 20, 30 and 40 carbons."""

from math import ceil

import numpy as np
from _o1_01 import CENTRE, GREY, OUT, STRUT, alkanes, page

from chb.figlib import FULL, figure, tint

WAX, WAGON = "#E9DFC3", 60                      # a wagon carries 60 tonnes
KG = {n: alkanes(n) / 1e6 for n in (10, 20, 30, 40)}
assert round(KG[10] * 1e6) == 75 and round(KG[20] * 1000) == 366 and round(KG[30]) == 4112 and ceil(KG[40] / 1000 / WAGON) == 1042


def wagon(c, x, y, s, full=0.0):
    """An open railway wagon with its wheels on the height y."""
    w, h, r = 2.6 * s, 0.95 * s, 0.16 * s
    if full:
        c.polygon([(x + 0.05 * s, y + 2 * r), (x + w - 0.05 * s, y + 2 * r), (x + w - 0.05 * s, y + 2 * r + full * h), (x + 0.05 * s, y + 2 * r + full * h)], fill=WAX, color=None)
    c.path([(x, y + 2 * r + h), (x, y + 2 * r), (x + w, y + 2 * r), (x + w, y + 2 * r + h)], color="ink", width=1.4 * s**0.3)
    for u in (0.16, 0.34, 0.66, 0.84):
        c.circle((x + u * w, y + r), r, n=26, fill="#94A3B8", color="ink", width=0.7)


@figure("o1-01-matchbox-bucket-wagon", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four drawings. 10 carbon atoms, 75 forms, 75 milligrams: a pinch of powder. 20 carbon atoms, 366,319 forms, 366 grams: a jar. 30 carbon atoms, "
            "4112 kilograms: a railway wagon with a thin layer on its floor. 40 carbon atoms, 62,000 tonnes: a train of 1042 wagons, "
            "each drawn as a tiny box.")
def collection(c):
    page(c, FULL, 2.2)
    rows = ((1.35, 10, "75 forms", "75 mg"), (4.2, 20, "366,319 forms", "366 g"), (7.75, 30, r"$4.1 \times 10^{9}$ forms", "4112 kg"),
            (11.5, 40, r"$6.2 \times 10^{13}$ forms", "62,000 tonnes"))
    for x, n, forms, mass in rows:
        c.text((x, 5.3), rf"$\mathrm{{C_{{{n}}}H_{{{2 * n + 2}}}}}$")
        c.text((x, 1.42), forms if "$" in forms else STRUT + forms, color="mutedtext")
        c.text((x, 0.92), STRUT + rf"\textbf{{{mass}}}", color=CENTRE)
    for x, words in ((1.35, "a pinch"), (4.2, "a jar"), (7.75, "a wagon"), (11.5, "1042 wagons")):
        c.text((x, 0.42), STRUT + words)
    c.segment((0.2, 2.1), (13.26, 2.1), color="muted", width=0.7)
    t = np.linspace(0, np.pi, 40)
    c.polygon([(1.35 + 0.32 * np.cos(u), 2.1 + 0.13 * np.sin(u)) for u in t], fill=WAX, color=GREY, width=0.7)
    x, y = 4.2, 2.1
    c.rounded_rect(x - 0.68, y, x + 0.68, y + 1.65, 0.16, fill="white", color="ink", width=1.0)
    c.polygon([(x - 0.62, y + 0.06), (x + 0.62, y + 0.06), (x + 0.62, y + 1.2), (x + 0.2, y + 1.3), (x - 0.3, y + 1.24), (x - 0.62, y + 1.16)], fill=WAX, color=None)
    c.polygon([(x - 0.6, y + 1.65), (x + 0.6, y + 1.65), (x + 0.6, y + 1.95), (x - 0.6, y + 1.95)], fill=tint(OUT, 0.5), color="ink", width=0.9)
    wagon(c, 6.3, 2.1, 1.1, 0.07)
    c.segment((6.1, 2.1), (9.4, 2.1), color="ink", width=1.4)
    many = ceil(KG[40] / 1000 / WAGON)                 # every wagon of the train is one small box
    for k in range(many):
        x, y = 9.85 + 0.108 * (k % 31), 2.2 + 0.077 * (k // 31)
        c.polygon([(x, y), (x + 0.085, y), (x + 0.085, y + 0.046), (x, y + 0.046)], fill="#8C7B4F", color=None)
