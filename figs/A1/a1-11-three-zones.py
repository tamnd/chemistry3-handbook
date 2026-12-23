"""A1, Chapter 11, fig:cal-three-zones. What you may say below the limit, between the two marks and above."""

from _a1_11 import ANALYTE, RIGHT, STRUT, TITRANT, WRONG, page, tint

from chb.figlib import FULL, figure

LOW, HIGH = 0.072, 0.24
assert round(3 * 0.0012 / 0.05, 3) == LOW and round(10 * 0.0012 / 0.05, 3) == HIGH
ZONES = ((0, LOW, WRONG, ("below", "0.08")), (LOW, HIGH, TITRANT, ("found,", "but no number")), (HIGH, 0.40, RIGHT, ("a number", "with a bar")))


@figure("a1-11-three-zones", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A scale from 0 to 0.40 milligrams per litre in three colours. From 0 to 0.072 one may say: below 0.08. From 0.072 to 0.24: found, but no number. Above 0.24: a number with a bar. The marks are three and ten times "
            "the scatter of the blank.")
def zones(c):
    page(c, FULL, 1.75)
    x = lambda v: 0.5 + 31.0 * v
    for a, b, ink, words in ZONES:
        c.polygon([(x(a), 1.25), (x(b), 1.25), (x(b), 2.95), (x(a), 2.95)], fill=tint(ink, 0.8), color=None)
        for k, t in enumerate(words):
            c.text(((x(a) + x(b)) / 2, 2.4 - 0.55 * k), STRUT + t, color=ink)
    c.arrow((x(0), 1.25), (13.2, 1.25), color="ink", width=1.1)
    for v in (0, 0.1, 0.2, 0.3, 0.4):
        c.segment((x(v), 1.15), (x(v), 1.35), color="ink", width=1.0)
        c.text((x(v), 0.85), f"{v:.1f}" if v else "0")
    c.text((x(0.25), 0.35), STRUT + "mg/L of the yellow dye", color="mutedtext")
    for v, t in ((LOW, "0.072: three times the scatter"), (HIGH, "0.24: ten times")):
        c.segment((x(v), 1.25), (x(v), 3.35), color=ANALYTE, width=1.8)
        c.text((x(v) - 0.1, 3.75), STRUT + t, pos="right", color=ANALYTE)
