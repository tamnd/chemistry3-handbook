"""O2, Chapter 5, fig:acy-lab-table. The ten esters of the lab, each on the same line of powers of ten, after Mabey and Mill 1978."""

import math

from _o2_05 import YEAR, page, scale, words

from chb.figlib import BACK, FULL, figure

H = 3.5
#        name, k at pH 7 in 1e-9 per second, the half-life in words, colour: what changes against ethyl acetate
PULL, ROOM, BOTH = "#B45309", "#1D4ED8", "#111827"
ROWS = (("methyl dichloroacetate", 300000, "38 minutes", PULL), ("methyl chloroacetate", 14000, "14 hours", PULL), ("phenyl acetate", 210, "38 days", PULL),
        ("benzyl acetate", 20, "1.1 years", BOTH), ("ethyl acetate", 11, "2.0 years", BOTH), ("ethyl propanoate", 8.8, "2.5 years", ROOM),
        ("ethyl butanoate", 3.8, "5.8 years", ROOM), ("propan-2-yl acetate", 2.6, "8.4 years", ROOM), ("ethyl 2-methylpropanoate", 2.3, "9.6 years", ROOM),
        (r"\textit{tert}-butyl acetate", 0.16, "140 years", ROOM))
UNIT = {"minutes": 60, "hours": 3600, "days": 86400, "years": YEAR}


@figure("o2-05-lab-table-of-1978", size=(FULL, H), aspect="auto", kind="graph",
        alt="Ten rows, one for each ester, with a dot at its half-life on a line of powers of ten. From the fastest: methyl dichloroacetate 38 minutes, methyl chloroacetate 14 "
            "hours, phenyl acetate 38 days, benzyl acetate 1.1 years, ethyl acetate 2 years, ethyl propanoate 2.5 years, ethyl butanoate 5.8 years, propan-2-yl acetate 8.4 "
            "years, ethyl 2-methylpropanoate 9.6 years, tert-butyl acetate 140 years. The last one is far to the right of the others.")
def table(c):
    page(c, FULL, H)
    y0, dy = 1.35, 0.68
    top = y0 + dy * len(ROWS)
    at = scale(c, 4.75, 13.0, y0 - 0.25, math.log10(600), math.log10(1000 * YEAR), marks=False)
    for t, s in (("1 hour", 3600), ("1 day", 86400), ("1 year", YEAR), ("100 years", 100 * YEAR)):
        x = at(math.log10(s))
        c.segment((x, y0 - 0.25), (x, top), color="light", width=0.7, layer=BACK)
        words(c, x, y0 - 0.68, t, "muted")
    for k, (name, rate, said, ink) in enumerate(ROWS):
        t = math.log(2) / (rate * 1e-9)
        number, unit = said.split()
        assert abs(t / UNIT[unit] / float(number) - 1) < 0.04, (name, t / UNIT[unit])
        y, x = top - dy * (k + 0.55), at(math.log10(t))
        words(c, 4.5, y, name, ink, "left")
        c.point((x, y), color=ink, r=2.8)
        words(c, x + 0.18 if k < 9 else x - 0.18, y, said, ink, "right" if k < 9 else "left")
    words(c, 0.2, 0.25, "brown: a poorer carbon atom", PULL, "right")
    words(c, 4.75, 0.25, "blue: less room for the partner", ROOM, "right")
    words(c, 13.3, 0.25, "black: to compare", BOTH, "left")
