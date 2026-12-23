"""E1, Chapter 8, fig:lau-label. The back of an invented box, and its six ranges as bars on one scale."""

from _e1 import page, tint
from _e1_08 import JOBS, STRUT
from _e1_label import pack

from chb.figlib import FULL, figure

RANGES = (("zeolites", 15, 30, 2), ("anionic surfactants", 5, 15, 1), ("oxygen-based bleaching agents", 5, 15, 4), ("non-ionic surfactants", 0, 5, 1),
          ("polycarboxylates", 0, 5, 2), ("soap", 0, 5, 1))
assert sum(a for _, a, _, _ in RANGES) == 25 and sum(b for _, _, b, _ in RANGES) == 75
LINES = ("15 to 30 \\%: zeolites", "5 to 15 \\%: anionic surfactants,", "oxygen-based bleaching agents", "less than 5 \\%: non-ionic", "surfactants, polycarboxylates,",
         "soap", "Enzymes (protease, amylase,", "lipase, cellulase), optical", "brighteners, perfume")


@figure("e1-08-label-with-ranges", size=(FULL, 2.6), kind="drawing",
        alt="The back of an invented box with its list of ingredients, and beside it six bars on a scale from 0 to 30 percent: zeolites from 15 to 30, "
            "anionic surfactants and bleaching agents from 5 to 15, and three others below 5 percent.")
def label(c):
    page(c, FULL, 2.6)
    pack(c, 0.1, 0.2, 5.5, 6.2, "POWDER FOR WHITE", LINES, colour="#0F6868")
    x0, k = 7.0, 6.2 / 30
    for p in (0, 5, 15, 30):
        c.segment((x0 + k * p, 0.95), (x0 + k * p, 6.1), color="light", width=0.7)
        c.label((x0 + k * p, 0.65), f"{p}\\,\\%", pos="center")
    c.text((x0 + 3.1, 0.2), STRUT + "of the mass of the powder", color="mutedtext")
    for i, (name, a, b, j) in enumerate(RANGES):
        y = 5.35 - 0.84 * i
        colour = JOBS[j][1]
        c.path([(x0 + k * a, y - 0.15), (x0 + k * b, y - 0.15), (x0 + k * b, y + 0.15), (x0 + k * a, y + 0.15)], closed=True, color=colour, width=0.8,
               fill=tint(colour, 0.6))
        c.text((x0 + (0 if a < 15 else k * 6), y + 0.42), STRUT + name, pos="right", gap=1, halo=True)
