"""S14, Chapter 1, fig:tie-bill-of-water. The bill for 2 H2 + O2 -> 2 H2O as steps up and down. The moving figure
put-in-get-out has the same numbers."""

from _s14_01 import MARK, PRICE, PULL, PUSH, page, steps

from chb.figlib import FULL, figure


@figure("s14-01-bill-of-water", size=(FULL, 2.65), kind="energy-profile",
        alt="A bill as steps. From the level of 2 H2 and O2 one step goes up by 9.0 eV, for two H-H bonds, and one by 5.2 eV, for the bond of O2. Then all atoms "
            "are single, 14.2 eV up. One long step goes down by 19.2 eV, for four O-H bonds, to 2 H2O, 5.0 eV below the start.")
def bill(c):
    page(c, FULL, 2.65)
    y, u = 1.75, 0.3
    rows = (("", 2 * PRICE["H-H"], PUSH), ("", PRICE["O=O"], PUSH), ("", -4 * PRICE["O-H"], PULL))
    x, w, g = 2.7, 2.35, 0.4
    levels = steps(c, x, y, rows, u, w=w, gap=g)
    at = [y + u * v for v in levels]
    c.segment((0.3, y), (x, y), color="ink", width=1.0)
    c.path([(x, y), (12.9, y)], color="muted", width=0.6, dash="dashed")
    c.label((1.4, y), r"2\ \mathrm{H_2} + \mathrm{O_2}", pos="above")
    c.text((x + w / 2, y), "break 2 H--H", pos="below", color=PUSH)
    c.label((x + w / 2 + 0.1, (at[0] + at[1]) / 2), "+9.0", pos="right", color=PUSH)
    c.text((x + w + g + w / 2, at[1]), "break O=O", pos="below", color=PUSH)
    c.label((x + w + g + w / 2 + 0.1, (at[1] + at[2]) / 2), "+5.2", pos="right", color=PUSH)
    c.text((x + w + g - 0.1, at[2]), "single atoms: 14.2 eV up", pos="left", color="mutedtext")
    z = x + 2 * (w + g)
    c.text((z + w + 0.1, y + 2.2), "make 4 O--H", pos="right", color=PULL)
    c.label((z + w + 0.1, y + 1.6), "-19.2", pos="right", color=PULL)
    c.label((z + w + 0.5, at[3]), r"2\ \mathrm{H_2O}", pos="below right")
    c.arrow((z - 0.5, y), (z - 0.5, at[3]), color=MARK, width=1.6)
    c.text((z - 0.65, (y + at[3]) / 2), "5.0 eV come out", pos="left", color=MARK)
