"""F6, Chapter 7, fig:krl-shares-of-chlorine. Six shares of chlorine with bricks of 35.5. The still picture of the moving figure krl-common-part."""

from _f6_07 import FULL, GREY, INK, SOURCE, figure, page, say, wall


ROWS = (("chlorine, the free gas", 71), ("hydrogen chloride", 35.5), ("mercury(II) chloride", 71), ("arsenic(III) chloride", 106.5), ("tin(IV) chloride", 142), ("iron(III) chloride", 213))
assert all(v / 35.5 == round(v / 35.5) for _, v in ROWS)


@figure("f6-07-shares-of-chlorine", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Six bars built from bricks of 35.5. Chlorine, the free gas, 71, two bricks. Hydrogen chloride 35.5, one. Mercury(II) "
            "chloride 71, two. Arsenic(III) chloride 106.5, three. Tin(IV) chloride 142, four. Iron(III) chloride 213, six.")
def shares_of_chlorine(c):
    page(c, FULL, 2.3)
    for k, (name, v) in enumerate(ROWS):
        y = 4.9 - 0.82 * k
        say(c, 4.0, y, name, pos="left", color=SOURCE if k == 0 else INK)
        end = wall(c, 4.2, y, 0.0365, v, 35.5, "Cl", h=0.52)
        say(c, end + 0.2, y, f"{v:g}", pos="right", color=SOURCE)
    c.segment((4.2, 5.35), (4.2, 0.35), color=GREY, width=1.0)
    say(c, 4.2, 5.55, "chlorine in one molecule, one brick = 35.5", pos="right", color=GREY)
