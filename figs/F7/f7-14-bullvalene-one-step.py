"""F7, Chapter 14, fig:flx-bullvalene. The ten carbon atoms of bullvalene before and after one step."""

from _f7_14 import BLUE, BONDS, CAGE, DOUBLE, GREY, ORANGE, RIGHT, WRONG, bonds_after, cage_step, model, page, spot3

from chb.figlib import FULL, figure

OFF, NEW, NOW = cage_step()
V = (3, 16, 1.2)


def fills(small, double):
    twin = {n for pair in double for n in pair}
    return [ORANGE if n in small else BLUE if n in twin else GREY for n in range(10)]


@figure("f7-14-bullvalene-one-step", size=(FULL, 3.0), kind="molecule-3d",
        alt="The cage of ten carbon atoms twice, with numbers from 1 to 10. Before the step the atoms 8, 9 and 10 make a ring of three at the bottom, and a red bond in it opens. A green broken line shows where the new bond closes. After the step another three atoms make the small ring, and the double bonds have new places.")
def step(c):
    page(c, FULL, 3.0)
    names = [str(n + 1) for n in range(10)]
    after, double = bonds_after(NEW)
    gone, come = (set(BONDS) - set(after)).pop(), (set(after) - set(BONDS)).pop()
    left, right = (*V, (3.0, 2.55)), (*V, (10.4, 2.55))
    line = [spot3(CAGE[n], left) for n in come]
    depth = sum(z for _, z in line) / 2
    model(c, left, CAGE, [b for b in BONDS if b != gone], names, fills((7, 8, 9), DOUBLE), 0.27, double=DOUBLE,
          more=[(depth - 0.3, lambda: c.segment(line[0][0], line[1][0], color=RIGHT, width=1.6, dash="dashed")),
                (sum(spot3(CAGE[n], left)[1] for n in gone) / 2 - 0.05, lambda: c.segment(spot3(CAGE[gone[0]], left)[0], spot3(CAGE[gone[1]], left)[0], color=WRONG, width=2.6))])
    small = NEW[7:]
    model(c, right, NOW, [b for b in after if b != come], names, fills(small, double), 0.27, double=double,
          more=[(sum(spot3(NOW[n], right)[1] for n in come) / 2 - 0.05, lambda: c.segment(spot3(NOW[come[0]], right)[0], spot3(NOW[come[1]], right)[0], color=RIGHT, width=2.6))])
    c.arrow((6.1, 4.2), (7.3, 4.2), width=2.0)
    for x, ring, word in ((3.0, (7, 8, 9), "the ring of three: "), (10.4, small, "the ring of three: ")):
        c.text((x, 0.75), word + ", ".join(str(n + 1) for n in sorted(ring)), size="small")
