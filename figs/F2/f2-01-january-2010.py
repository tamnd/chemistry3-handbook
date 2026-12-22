"""F2, Chapter 1, fig:rsk-january-2010. The case of the report of 2011 as a line of time."""

from _f2_01 import CALM, HOT, OIL, STEEL, tint, words

from chb.figlib import FULL, figure


def at(t):
    return 0.55 + 2.42 * (t - 2006.9)


ABOVE = [(at(2007.05), at(2007.05), ["two accidents in the", "same groups, no one hurt"], OIL, "right"), (at(2009.0), at(2009.12), ["about a year before:", "the student begins"], "ink", "center"),
         (at(2010.02), at(2010.45), ["7 January 2010:", "the accident"], HOT, "center")]
BELOW = [(at(2008.79), at(2008.79), ["October 2008: the project", "begins, with a spoken limit"], "ink", "center"),
         (at(2009.95), at(2010.35), ["a month before:", "50 to 300 mg at a time"], "ink", "center"), (at(2011.8), at(2011.7), ["19 October 2011:", "the report"], CALM, "center")]


@figure("f2-01-january-2010", size=(FULL, 1.65), kind="graph",
        alt="A line of time from 2007 to 2012. About 2007: two accidents in the same groups, nobody hurt. October 2008: the project begins, with a spoken limit. About a year before the "
            "accident the student begins. In the month before: batches of 50 to 300 mg. 7 January 2010: the accident, then a stop of about four months. 19 October 2011: "
            "the report.")
def january(c):
    c.view(0, 13.4, 0, 4.15)
    y = 2.1
    c.path([(0.2, y), (13.3, y)], width=1.6, arrow="->")
    for t in range(2007, 2013):
        c.segment((at(t), y - 0.1), (at(t), y + 0.1), width=1.0)
        words(c, at(t) + (0.35 if t == 2010 else 0.02), y - 0.3, str(t), color=STEEL)
    c.polygon([(at(2007), y + 0.06), (at(2007.25), y + 0.06), (at(2007.25), y + 0.24), (at(2007), y + 0.24)], fill=tint(OIL, 0.3), color=None)
    c.polygon([(at(2010.02), y + 0.06), (at(2010.02 + 4 / 12), y + 0.06), (at(2010.02 + 4 / 12), y + 0.24), (at(2010.02), y + 0.24)], fill=tint(CALM, 0.4), color=None)
    words(c, at(2010.42), y + 0.3, "4 months of stop", color=CALM, pos="right")
    for (x, xt, lines, colour, pos), up in [(m, 1) for m in ABOVE] + [(m, -1) for m in BELOW]:
        end = y + 1.05 if up > 0 else y - 1.0
        c.path([(x, y), (x, y + (0.62 if up > 0 else -0.6)), (xt if pos == "center" else x, end)], color=colour, width=0.9)
        c.circle((x, y), 0.13 if colour == HOT else 0.09, fill=colour, color=None)
        words(c, xt - (0.35 if pos == "right" else 0), end + (0.65 if up > 0 else -0.24), lines, color=colour, pos=pos)
