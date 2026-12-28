"""M3, Chapter 6, fig:jnc-one-more. Phosphorus and boron in the net of silicon, each with its outer electrons counted."""

from _m3_06 import ATOM, BACK, ELECTRON, FILL, FULL, HOLE, MARK, dot, figure, page, say

STEP = 1.7


@figure("m3-06-one-more-one-less", size=(FULL, 2.9), kind="structure",
        alt="Two atoms, each with four silicon neighbours and two electrons on each bond. The left one is phosphorus: five outer electrons and 15 protons, and one blue electron sits beside the "
            "bonds. The right one is boron: three outer electrons and 5 protons, and one bond has an empty ring in place of an electron.")
def both(c):
    page(c, FULL, 2.9)
    for x, mid, head, foot in ((3.4, "P", "5 outer electrons, 4 bonds", "one electron is left over"), (9.9, "B", "3 outer electrons, 4 bonds", "one seat is empty")):
        y = 3.75
        for k, (dx, dy) in enumerate(((1, 0), (0, 1), (-1, 0), (0, -1))):
            end = (x + STEP * dx, y + STEP * dy)
            c.segment((x, y), end, color="muted", width=0.7, layer=BACK)
            c.segment(end, (end[0] + 0.62 * dx, end[1] + 0.62 * dy), color="muted", width=0.7, layer=BACK)
            for s in (-1, 1):
                p = (x + (STEP / 2 + 0.17 * s) * dx, y + (STEP / 2 + 0.17 * s) * dy)
                if mid == "B" and k == 0 and s == -1:
                    dot(c, *p, HOLE, r=0.15)
                else:
                    c.circle(p, 0.09, color=ATOM, width=0.5, fill=ATOM, layer=MARK)
            c.circle(end, 0.38, color=ATOM, width=0.7, fill="#E5E7EB", layer=FILL)
            c.text(end, "Si")
        c.circle((x, y), 0.42, color=ATOM, width=1.4, fill="#FDE68A", layer=FILL)
        c.text((x, y), mid)
        say(c, x, 6.95, head)
        say(c, x, 0.65, foot)
    dot(c, 4.25, 4.6, ELECTRON, r=0.16)
    say(c, 4.5, 4.75, "extra electron", pos="right")
    say(c, 10.35, 4.75, "electron hole", pos="right")
    c.path([(10.95, 4.5), (10.65, 3.98)], color="muted", width=0.8, arrow="->")
