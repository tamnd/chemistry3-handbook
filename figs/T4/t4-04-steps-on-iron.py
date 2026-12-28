"""T4, Chapter 4, Section 4. Six steps on an iron surface, with the slow one marked. Drawn as an idea."""

from _t4_04 import FAST, FULL, figure, iron, page, panel, pt, says, words

H = 3.3
TITLES = ("1  they land", "2  nitrogen splits", "3  hydrogen splits", "4  the first H", "5  the third H", "6  ammonia leaves")


def group(c, x, y, h, r=0.24):
    """A nitrogen atom on the metal with h hydrogen atoms round it."""
    for dx, dy in ((-0.34, 0.2), (0.34, 0.2), (0.0, 0.4))[:h]:
        pt.molecule(c, (x + dx, y + dy), "H", r=r)
    pt.molecule(c, (x, y), "N", r=r)


@figure("t4-04-steps-on-iron", size=(FULL, H), kind="particles",
        alt="Six pictures of the same iron surface. One: nitrogen and hydrogen land. Two, marked as the slow step: the two nitrogen atoms come apart and sit on the iron. Three: hydrogen comes apart. Four: a hydrogen atom joins a nitrogen atom. Five: the third hydrogen atom joins. Six: ammonia flies off, and the iron is as it was.")
def way(c):
    page(c, FULL, H)
    for k, title in enumerate(TITLES):
        x, y = 0.1 + 4.5 * (k % 3), 4.6 - 4.0 * (k // 3)
        slow = k == 1
        panel(c, x, y, x + 4.25, y + 3.65, title, colour=FAST if slow else "#6B7280", share=0.9 if slow else 0.96)
        sit = iron(c, x + 0.45, y + 0.6, 9)
        if k == 0:
            pt.molecule(c, (x + 1.2, y + 2.3), "N2", r=0.24, turn=25)
            pt.molecule(c, (x + 3.1, y + 2.3), "H2", r=0.24, turn=70)
            c.arrow((x + 1.2, y + 1.85), (x + 1.2, y + 1.15), width=1.0)
            c.arrow((x + 3.1, y + 1.85), (x + 3.1, y + 1.15), width=1.0)
        elif k == 1:
            pt.molecule(c, (x + 1.0, sit), "N", r=0.24)
            pt.molecule(c, (x + 2.15, sit), "N", r=0.24)
            c.arrow((x + 1.55, y + 1.75), (x + 1.05, y + 1.4), width=1.0)
            c.arrow((x + 1.6, y + 1.75), (x + 2.1, y + 1.4), width=1.0)
            words(c, x + 1.95, y + 2.2, "the slow step", colour=FAST)
        elif k == 2:
            pt.molecule(c, (x + 0.8, sit), "N", r=0.24)
            pt.molecule(c, (x + 1.75, sit), "N", r=0.24)
            for dx in (2.35, 2.8, 3.25, 3.65):
                pt.molecule(c, (x + dx, sit - 0.06), "H", r=0.24)
        elif k == 3:
            group(c, x + 1.0, sit, 1)
            pt.molecule(c, (x + 2.0, sit), "N", r=0.24)
            for dx in (2.8, 3.25, 3.65):
                pt.molecule(c, (x + dx, sit - 0.06), "H", r=0.24)
        elif k == 4:
            group(c, x + 1.0, sit, 3)
            group(c, x + 2.5, sit, 2)
            pt.molecule(c, (x + 3.45, sit - 0.06), "H", r=0.24)
        else:
            pt.molecule(c, (x + 1.3, y + 2.3), "NH3", r=0.24, turn=10)
            c.arrow((x + 1.3, y + 1.15), (x + 1.3, y + 1.75), width=1.0)
            words(c, x + 3.0, y + 1.7, ["free", "again"])
    says(c, 13.3, 0.25, "drawn as an idea")
