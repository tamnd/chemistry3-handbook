"""B2, Chapter 9: check disguise."""

from _b2_09 import BOOKS, GREY, METAL, NITROGEN, carbon, page, tint, words
from _b2_ideas import box, link
from chb.figlib import FULL, figure


@figure("b2-09-check-disguise", size=(FULL, 2.0), aspect="auto", kind="drawing",
        alt="A way with arrows. Leucine hands an amino group to place A in the muscle. From there it goes to place B in the blood. "
            "In the liver the nitrogen goes to glutamate and to urea, and the carbon of the carrier is place C, from which an arrow "
            "leads to glucose.")
def check_disguise(c):
    page(c, FULL, 2.0)
    for x0, x1, t in ((0.2, 5.4, "muscle"), (5.6, 8.0, "blood"), (8.2, 13.26, "liver")):
        c.rounded_rect(x0, 0.25, x1, 4.35, 0.2, color=METAL, width=0.9, fill=tint("#DC2626", 0.93) if t == "blood" else "white")
        words(c, (x0 + x1) / 2, 4.65, t, GREY)
    a = box(c, 1.35, 2.3, 1.9, 0.75, "leucine")
    b = box(c, 4.3, 2.3, 1.3, 0.9, r"\textbf{A}", NITROGEN)
    d = box(c, 6.8, 2.3, 1.3, 0.9, r"\textbf{B}", NITROGEN)
    e = box(c, 9.4, 3.3, 1.9, 0.75, "glutamate")
    f = box(c, 12.2, 3.3, 1.5, 0.75, "urea")
    h = box(c, 9.4, 1.2, 1.3, 0.9, r"\textbf{C}", BOOKS["carbon"])
    i = box(c, 12.1, 1.2, 1.7, 0.75, "glucose")
    for p, q in ((a, b), (b, d), (d, e), (e, f)):
        link(c, p, q, colour=NITROGEN, width=1.5)
    for p, q in ((d, h), (h, i)):
        link(c, p, q, colour=BOOKS["carbon"], width=1.3)
