"""F2, Chapter 2, fig:lbl-seven-weeks-in-2014. Three accidents of one kind. Dates and numbers: CSB, release of 30 October 2014."""

from datetime import date

from _f2_label import MARK, card, left

from chb.figlib import FULL, figure

EVENTS = [(date(2014, 9, 3), "3 September", ["a museum in Reno", "13 people hurt,", "most of them children"]),
          (date(2014, 9, 15), "15 September", ["a school in Denver", "4 students burned,", "one severely"]),
          (date(2014, 10, 20), "20 October", ["scouts in Illinois", "3 children and", "1 adult hurt"])]
assert (EVENTS[2][0] - EVENTS[0][0]).days == 47


@figure("f2-02-seven-weeks-in-2014", size=(FULL, 2.45), kind="graph",
        alt="A time line from the end of August to the end of October 2014 with three points. 3 September: a museum in Reno, 13 people hurt, most of them children. "
            "15 September: a school in Denver, 4 students burned, one severely. 20 October: scouts in Illinois, 3 children and 1 adult hurt. Below: each time the "
            "fire ran back into a large bottle, and nothing stood between the table and the audience.")
def weeks(c):
    c.view(0, 13.4, 0, 6.2)
    start = date(2014, 8, 31)

    def x(d):
        return 0.7 + (d - start).days / 56 * 12.0
    c.segment((0.7, 2.3), (12.7, 2.3), width=1.2)
    for k in range(9):
        t = 0.7 + k * 1.5
        c.segment((t, 2.2), (t, 2.4), width=0.8)
    c.text((6.7, 1.85), "one step is one week", size="small", color="muted", gap=0)
    for (d, day, words), xc in zip(EVENTS, (1.95, 6.2, 11.3)):
        c.path([(x(d), 2.3), (x(d), 2.75), (xc, 3.0), (xc, 3.2)], color=MARK, width=1.0)
        c.circle((x(d), 2.3), 0.16, fill=MARK, color=None)
        card(c, xc - 1.95, 3.2, xc + 1.95, 6.1)
        left(c, xc - 1.75, 5.7, day, color=MARK)
        left(c, xc - 1.75, 5.05, words, size="small", step=0.5)
    c.text((6.7, 1.05), "Each time: the fire ran back into a large bottle,", gap=0)
    c.text((6.7, 0.5), "and nothing stood between the table and the audience.", gap=0)
