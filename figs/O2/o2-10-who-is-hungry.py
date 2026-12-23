"""O2, Chapter 10, fig:dir-hungry. Five sources, five helpers, five electrophiles, with the poor atom marked."""

from _o2 import page
from _o2_10 import POOR, heading, say, tint

from chb.figlib import FULL, figure
from chb.figlib.tikz import FILL

H = 3.3
ROWS = (                                                                # source, helper, electrophile before, the marked atom, and after it
    (r"\mathrm{Br_2}", r"\mathrm{FeBr_3}", r"", r"\mathrm{Br}", r"\mathrm{-Br\cdots FeBr_3}", "a bromine atom that is pulled"),
    (r"\mathrm{RCOCl}", r"\mathrm{AlCl_3}", r"\mathrm{R-}", r"\mathrm{C}", r"\mathrm{{\equiv}O^{+}}", "an acylium ion"),
    (r"\mathrm{RCl}", r"\mathrm{AlCl_3}", r"", r"\mathrm{R}", r"^{+}", "an alkyl cation"),
    (r"\mathrm{SO_3}", r"\mathrm{acid}", r"\mathrm{O_2}", r"\mathrm{S}", r"\mathrm{{=}O}", "sulfur trioxide"),
    (r"\mathrm{acid}", r"\mathrm{none}", r"", r"\mathrm{H}", r"^{+}", "a hydrogen ion"),
)
WIDTH = {r"": 0.0, r"\mathrm{R-}": 0.42, r"\mathrm{O_2}": 0.42}


@figure("o2-10-who-is-hungry", size=(FULL, H), aspect="auto", kind="structure",
        alt="A list with three columns: in the bottle, helper, electrophile. Br2 with FeBr3 gives Br-Br held by FeBr3. RCOCl with AlCl3 gives the acylium ion. RCl with AlCl3 gives the cation of R. SO3 stands as it is. An acid gives a hydrogen ion. "
            "In the last column the atom that takes the pair has a blue disc: Br, C, R, S and H.")
def hungry(c):
    page(c, FULL, H)
    for x, words in ((0.3, "in the bottle"), (3.0, "helper"), (5.6, "the electrophile")):
        heading(c, x, 7.95, words, pos="right")
    c.segment((0.2, 7.55), (13.2, 7.55), color="ink", width=0.8)
    for k, (source, helper, before, atom, after, name) in enumerate(ROWS):
        y = 6.85 - 1.4 * k
        c.label((0.3, y), source, pos="right", gap=0)
        if helper == r"\mathrm{none}":
            say(c, 3.0, y, "none", pos="right")
        else:
            c.label((3.0, y), helper, pos="right", gap=0)
        x = 6.1 + WIDTH[before]
        if before:
            c.label((x - 0.24, y), before, pos="left", gap=0)
        c.circle((x, y), 0.27, color=POOR, width=0.9, fill=tint(POOR, 0.8), layer=FILL)
        c.label((x, y), atom, pos="center")
        c.label((x + 0.3, y), after, pos="right", gap=0)
        say(c, 9.2, y, name, pos="right")
        if k < 4:
            c.segment((0.2, y - 0.7), (13.2, y - 0.7), color="light", width=0.7)
