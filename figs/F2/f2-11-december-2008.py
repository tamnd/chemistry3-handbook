"""F2, Chapter 11, fig:air-december. Two time lines of one fire, after the report of the state of California of 23 December 2009 and the agreement of July 2012."""

from datetime import date

from _f2_11 import HOT, STEEL, tint
from _f2_label import card, left

from chb.figlib import FULL, figure

FIRST, VISIT, FLASK, FIRE = date(2007, 11, 13), date(2008, 10, 30), date(2008, 12, 22), date(2008, 12, 29)
CHARGES = date(2011, 12, 27)
assert (FIRE - VISIT).days == 60
assert (FIRE - FLASK).days == 7
assert (CHARGES - FIRE).days == 1093
BEFORE = [(FIRST, "November 2007", ("burning alcohol", "on a shirt,", "no coat"), 1.65), (VISIT, "30 October 2008", ("a visit for safety:", "no coats, no gloves,", "no eye protection"), 5.0),
          (FLASK, "a week before", ("a flask bursts,", "burns and cuts,", "no coat"), 8.35), (FIRE, "29 December", ("the fire,", "no coat"), 11.7)]
AFTER = [(date(2009, 5, 4), "May 2009", "a penalty", 2.3), (CHARGES, "27 December 2011", "charges", 5.65), (date(2012, 7, 27), "July 2012", "the agreement", 9.0), (date(2016, 7, 27), "July 2016", "its last day", 12.1)]


@figure("f2-11-december-2008", size=(FULL, 3.02), kind="graph",
        alt="Two time lines. The upper one goes from November 2007 to January 2009. November 2007: burning alcohol on a shirt, no coat. 30 October 2008: a visit for safety finds no coats, no gloves and no eye "
            "protection. A week before the fire: a flask bursts, burns and cuts, no coat. 29 December 2008: the fire, no coat. The lower one goes from 2009 to 2016. May 2009: a penalty. "
            "27 December 2011: charges. July 2012: the agreement. July 2016: its last day.")
def december(c):
    c.view(0, 13.4, 0, 7.63)

    def month(d):
        return 0.5 + ((d.year - 2007) * 12 + d.month - 11 + (d.day - 1) / 31) / 15 * 12.4

    def year(d):
        return 0.5 + (d.toordinal() - date(2008, 12, 1).toordinal()) / (date(2016, 12, 1).toordinal() - date(2008, 12, 1).toordinal()) * 12.4
    y = 4.5
    c.segment((0.5, y), (12.9, y), width=1.2)
    for k in range(16):
        c.segment((0.5 + k * 12.4 / 15, y - 0.1), (0.5 + k * 12.4 / 15, y + 0.1), width=0.7)
    c.text((0.5, y - 0.4), r"\strut before the fire: one step is a month", pos="right", gap=0, color="mutedtext")
    for d, day, words, xc in BEFORE:
        hot = HOT if d == FIRE else STEEL
        c.path([(month(d), y), (month(d), y + 0.3), (xc, y + 0.55), (xc, y + 0.8)], color=hot, width=1.0)
        c.circle((month(d), y), 0.14, fill=hot, color=None)
        card(c, xc - 1.6, y + 0.8, xc + 1.6, 7.55, color=hot)
        left(c, xc - 1.45, 7.17, r"\strut " + day, size="normalsize", color=hot)
        left(c, xc - 1.45, 6.64, [r"\strut " + w for w in words], size="normalsize", step=0.48)
    y = 2.6
    c.polygon([(year(AFTER[2][0]), y - 0.13), (year(AFTER[3][0]), y - 0.13), (year(AFTER[3][0]), y + 0.13), (year(AFTER[2][0]), y + 0.13)], fill=tint(STEEL, 0.6), color=None)
    c.segment((0.5, y), (12.9, y), width=1.2)
    for k in range(2009, 2017):
        c.segment((year(date(k, 1, 1)), y - 0.13), (year(date(k, 1, 1)), y + 0.13), width=0.7)
        c.text((year(date(k, 7, 1)), y + 0.42), r"\strut " + str(k), gap=0, color="mutedtext")
    c.circle((year(FIRE), y), 0.14, fill=HOT, color=None)
    for d, day, words, xc in AFTER:
        c.path([(year(d), y), (year(d), y - 0.4), (xc, y - 0.7), (xc, y - 0.95)], color=STEEL, width=1.0)
        c.circle((year(d), y), 0.14, fill=STEEL, color=None)
        c.text((xc, y - 1.25), r"\strut " + day, gap=0)
        c.text((xc, y - 1.75), r"\strut " + words, gap=0)
    c.text((0.5, 0.15), r"\strut after the fire: one step is a year", pos="right", gap=0, color="mutedtext")
