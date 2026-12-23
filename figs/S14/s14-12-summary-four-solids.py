"""S14, Chapter 12, fig:des-summary-four-solids. The volume on one page: what holds, what it needs to come apart, what follows."""

from _s14_12 import COLOUR, KINDS, NETS, badge, page, tint

from chb.figlib import FULL, figure

HEAD = {"molecular": "small molecules", "ionic": "ions", "metallic": "metal", "giant": "giant covalent"}
WORDS = {"molecular": ("clouds pull weakly", "between molecules", "melts early", "does not conduct", "sugar, water, iodine"),
         "ionic": ("$+$ and $-$ pull", "in all directions", "melts late, snaps", "melted: conducts", "table salt, MgO"),
         "metallic": ("ions share a pool", "of electrons", "bends", "conducts", "iron, tin, copper"),
         "giant": ("strong bonds", "from edge to edge", "melts late, hard", "seldom conducts", "quartz, silicon")}


@figure("s14-12-summary-four-solids", size=(FULL, 2.75), kind="map",
        alt="Four columns, one for each structure, with a small picture of its net. Small molecules: clouds pull weakly between molecules, melts early, does not conduct. Ions: plus and minus pull in "
            "all directions, melts late and snaps, conducts when melted. Metal: ions share a pool of electrons, bends, conducts when dry. Giant covalent: strong bonds from edge to edge, "
            "melts late, hard, seldom conducts.")
def summary(c):
    page(c, FULL, 2.75)
    for k, kind in enumerate(KINDS):
        x, colour = 1.73 + 3.335 * k, COLOUR[kind]
        c.rounded_rect(x - 1.61, 0.1, x + 1.61, 6.88, 0.12, color=colour, width=1.1, fill=tint(colour, 0.94))
        badge(c, x, 6.5, kind, 0.56, 0.38)
        c.text((x, 5.95), r"\strut \textbf{" + HEAD[kind] + "}", pos="center", color=colour)
        NETS[kind](c, x, 4.33, 1.35)
        for i, w in enumerate(WORDS[kind]):
            y = (2.75, 2.35, 1.72, 1.24, 0.52)[i]
            c.text((x, y), r"\strut " + w, pos="center", size="footnotesize", color="mutedtext" if i == 4 else "ink")
        c.segment((x - 1.4, 2.03), (x + 1.4, 2.03), color=colour, width=0.6)
        c.segment((x - 1.4, 0.88), (x + 1.4, 0.88), color=colour, width=0.6)
