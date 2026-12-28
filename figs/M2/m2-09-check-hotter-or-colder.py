"""Check question: two invented salts on log paper. Which one has the more expensive pair?"""

from _m2_vac import *

TS = (1000, 800, 600, 500)


def own(t, pair):
    return 1e-5 * math.exp(-pair / (2 * KB) * (1 / t - 1 / 800))


@figure("m2-09-check-hotter-or-colder", size=(3.96, 2.5), aspect="auto", kind="graph",
        alt="Log paper with two straight lines that cross at 800 kelvin at a share of 1 in 100,000. Line A falls from 3 in 10,000 at 1000 kelvin to 3 in 10,000,000,000 at 500 kelvin. Line B falls from 6 in 100,000 to 5 in 100,000,000.")
def two(c):
    page(c, 3.96, 2.5)
    at = plot(c, 1.5, 1.2, 8.0, 4.3, (0.95, 2.1), (-10, -3), [1000 / t for t in TS], list(range(-10, -2)), "temperature in K", "share of empty places",
              xwords=[str(t) for t in TS], ywords=[tens(k) for k in range(-10, -2)])
    for pair, ink, name in ((2.4, ROSE, "A"), (1.2, TEAL, "B")):
        ends = [at(1000 / t, math.log10(own(t, pair))) for t in (1000, 500)]
        c.segment(*ends, color=ink, width=2.2)
        words(c, ends[1][0] + 0.28, ends[1][1], name, colour=ink)
    note(c, 1.5, 0.42, "invented for this page", "right")
