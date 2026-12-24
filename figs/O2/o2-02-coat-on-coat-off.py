"""O2, Chapter 2, fig:add-coat. The idea of a protecting group in four pictures: coat on, work, coat off."""

from _o2_02 import CENTRE, FULL, NEW, OLD, SUGAR, both, figure, page, say, tint

H = 1.75


def rod(c, x, y, coat, changed):
    """A molecule as a rod with two groups: C=O at the left, with a coat or without one, and a second group at the right."""
    c.segment((x - 0.75, y), (x + 0.75, y), width=2.0)
    if coat:
        c.rounded_rect(x - 1.38, y - 0.6, x - 0.22, y + 0.6, 0.3, color=CENTRE, width=1.6, fill=tint(CENTRE, 0.8))
    c.circle((x - 0.8, y), 0.36, color=OLD, width=1.1, fill=tint(OLD, 0.88))
    c.text((x - 0.8, y), r"$\mathrm{C{=}O}$", size="footnotesize")
    ink = SUGAR if changed else NEW
    c.rounded_rect(x + 0.45, y - 0.34, x + 1.15, y + 0.34, 0.05, color=ink, width=1.1, fill=tint(ink, 0.88))
    c.text((x + 0.8, y), "new" if changed else "old", color=ink, size="footnotesize")


@figure("o2-02-coat-on-coat-off", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A molecule drawn as a rod with a C=O group at the left end and another group at the right end, four times. First both are free. Then a coat lies over the C=O group. "
            "Then the group at the right is a new one. At last the coat is gone, and the C=O group is as it was.")
def coat(c):
    page(c, FULL, H)
    xs, y = (1.45, 5.0, 8.5, 12.0), 2.5
    for x, on, new in zip(xs, (False, True, True, False), (False, False, True, True)):
        rod(c, x, y, on, new)
    for a, t in zip(xs, ("coat on", "work", "coat off")):
        c.arrow((a + 1.35, y), (a + 2.0, y), width=1.0)
        say(c, a + 1.7, y + 1.0, t)
    for x, t in zip(xs, (("both groups", "are free"), ("the ketone", "is quiet"), ("the other group", "is changed"), ("the ketone", "is back"))):
        say(c, x, 1.0, *t)
