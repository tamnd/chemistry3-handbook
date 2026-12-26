"""O3, Chapter 12: lab shakes until they meet."""

from _o3_12 import hold, shakes, STRINGS
from _o3_12_draw import FULL, page, ACID, CENTRE, computed, GREY, model, words, figure


@figure("o3-12-lab-shakes-until-they-meet", size=(FULL, 3.3), aspect="auto", kind="graph",
        alt="Two pages with four rows, for strings of 2, 5 and 10 centimetres and for no string, and an axis for the number "
            "of shakes from 0 to 140. The left page is empty. The right one has ten open points in each row, a thick mark at "
            "their mean and a thin line at 7, 20, 40 and 57 shakes.")
def lab_shakes_until_they_meet(c):
    page(c, FULL, 3.3)
    data = shakes()
    for j, (x0, wide) in enumerate(((1.9, 4.4), (8.3, 4.8))):
        top = 140
        at = lambda u: x0 + wide * u / top
        c.segment((x0, 1.35), (x0 + wide, 1.35), color="ink", width=0.8)
        for u in (0, 20, 40, 60, 80, 100, 120, 140):
            c.segment((at(u), 1.35), (at(u), 7.0), color="light", width=0.5, layer=0)
            if u % 40 == 0:
                words(c, at(u), 1.0, str(u), "mutedtext")
        words(c, x0 + wide / 2, 0.5, "shakes until they hold")
        words(c, x0 + wide / 2, 7.65, ("your counts", "a program")[j], ("ink", CENTRE)[j])
        for i, name in enumerate(("2 cm", "5 cm", "10 cm", "no string")):
            y = 6.35 - 1.35 * i
            words(c, x0 - 0.2, y, name, pos="left")
            c.segment((x0, y - 0.4), (x0 + wide, y - 0.4), color=GREY, width=0.6)
            if j == 1:
                seen = {}
                for v in data[i]:
                    n = seen[v // 4] = seen.get(v // 4, 0) + 1
                    computed(c, at(v), y - 0.28 + 0.2 * (n - 1), ACID, 0.085)
                true, mean = 1 / hold(STRINGS[i]), sum(data[i]) / 10
                c.segment((at(true), y - 0.4), (at(true), y + 0.5), color="ink", width=0.8, layer=4)
                c.segment((at(mean), y - 0.45), (at(mean), y + 0.12), color=CENTRE, width=3.0, layer=4)
    model(c, 13.4, 7.65)
