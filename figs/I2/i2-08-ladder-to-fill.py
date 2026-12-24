"""I2, Chapter 8, fig:mlo-sheet. The empty ladder for the paper lab, with places for paper electrons."""

from _i2_08 import COLOURS, LEVELS, page
from chb.figlib import FULL, figure


@figure("i2-08-ladder-to-fill", size=(FULL, 3.6), aspect="auto", kind="energy-profile",
        alt="A sheet with one large empty ladder: boxes for the levels a1g one, t1u three, e g two, then t2g three and e g star two. On the right lines to write: the ion, electrons of the ligands, d electrons, single electrons, foretold "
            "magnet, and how far the lower shelf moved.")
def ladder_to_fill(c):
    page(c, FULL, 3.6)
    for (name, count, _), hue, y in zip(LEVELS[:5], COLOURS, (0.6, 1.95, 3.3, 5.45, 7.55), strict=False):
        wide = count * 1.15 + (count - 1) * 0.12
        for k in range(count):
            a = 3.4 - wide / 2 + k * 1.27
            c.rounded_rect(a, y, a + 1.15, y + 1.0, 0.06, color=hue, width=1.1)
            c.segment((a, y), (a + 1.15, y), color=hue, width=2.6)
        c.label((3.4 + wide / 2 + 0.15, y + 0.5), rf"\mathrm{{{name}}}", pos="right", gap=0, color=hue)
    c.segment((0.3, 4.75), (13.1, 4.75), color="muted", width=0.8, dash="dashed")
    c.text((0.3, 5.0), r"\strut electrons of the metal", pos="right", gap=0, color="muted")
    c.text((0.3, 0.2), r"\strut electrons of the ligands", pos="right", gap=0, color="muted")
    for k, words in enumerate(("ion", "from six ligands", "d electrons", "single electrons", "gap, measured", "drawn to a magnet?")):
        y = 8.2 - 1.32 * k
        c.text((7.7, y), r"\strut " + words, pos="right", gap=0)
        c.segment((10.9, y - 0.2), (13.1, y - 0.2), color="muted", width=0.8)
