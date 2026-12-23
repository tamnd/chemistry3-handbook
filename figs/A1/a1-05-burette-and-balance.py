"""A1, Chapter 5, fig:abt-burette-balance. The same titration, read as a volume and as a mass."""

from _a1_05 import ANALYTE, STRUT, TITRANT, burette, drop, flask, page, tint

from chb.figlib import FULL, figure


@figure("a1-05-burette-and-balance", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="Left: a burette over a flask, with the readings 0.35 and 25.12 mL, so 24.77 mL. Right: a bottle with a dropper on a balance, with the readings 81.46 g "
            "before and 56.64 g after, so 24.82 g.")
def two_ways(c):
    page(c, FULL, 2.75)
    c.segment((0.6, 0.85), (6.1, 0.85), color="#8A8F98", width=2.0)
    flask(c, 2.0, 0.9, 1.9, tint(ANALYTE, 0.72), 0.4)
    burette(c, 2.0, 2.9, 3.7, 0.45, tint(TITRANT, 0.6), 0.24)
    drop(c, 2.0, 2.62, 0.075, tint(TITRANT, 0.4))
    assert round(25.12 - 0.35, 2) == 24.77 and round(81.46 - 56.64, 2) == 24.82
    for y, t in ((5.6, "before: 0.35 mL"), (4.9, "after: 25.12 mL"), (4.0, "used: 24.77 mL")):
        c.text((2.9, y), STRUT + t, pos="right", color=TITRANT if y < 4.5 else "ink")
    c.text((2.9, 3.4), STRUT + "good to 0.02 mL", pos="right", color="mutedtext")
    c.text((2.0, 0.35), STRUT + "read the volume")
    c.segment((6.75, 0.6), (6.75, 6.7), color="light", width=1.0)
    x = 9.0
    c.rounded_rect(x - 1.5, 0.85, x + 1.5, 1.75, 0.12, color="#5B6472", width=1.0, fill="#EEF1F4")
    c.rounded_rect(x - 0.72, 1.02, x + 0.72, 1.55, 0.05, color="#5B6472", width=0.7, fill="white")
    c.text((x, 1.285), STRUT + "56.64 g", gap=0)
    c.segment((x - 1.3, 1.9), (x + 1.3, 1.9), color="#5B6472", width=2.4)
    c.polygon([(x - 0.7, 1.95), (x + 0.7, 1.95), (x + 0.7, 2.75), (x - 0.7, 2.75)], fill=tint(TITRANT, 0.6), color=None)
    c.path([(x - 0.7, 3.55), (x - 0.7, 1.95), (x + 0.7, 1.95), (x + 0.7, 3.55), (x + 0.3, 4.05), (x + 0.3, 4.4), (x - 0.3, 4.4), (x - 0.3, 4.05), (x - 0.7, 3.55)],
           color="#5B6472", width=1.1)
    c.path([(x - 0.08, 4.4), (x - 0.03, 4.95), (x + 0.03, 4.95), (x + 0.08, 4.4)], color="#5B6472", width=1.0)
    for y, t in ((5.6, "before: 81.46 g"), (4.9, "after: 56.64 g"), (4.0, "used: 24.82 g")):
        c.text((10.0, y), STRUT + t, pos="right", color=TITRANT if y < 4.5 else "ink")
    c.text((10.0, 3.4), STRUT + "good to 0.02 g", pos="right", color="mutedtext")
    c.text((x, 0.35), STRUT + "weigh what has left")
