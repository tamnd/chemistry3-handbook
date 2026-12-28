"""T4, Chapter 12, Section 4. Three moments at one atom of rhodium."""

import math

from _t4_12 import FULL, GREY, MARK, NEWBOND, arrow, elements, figure, mol, page, panel, says, words

H = 2.6


@figure("t4-12-rhodium-as-a-meeting-place", size=(FULL, H), kind="mechanism",
        alt="Three pictures of one rhodium atom. First: it holds a carbon monoxide, and a methyl group with an iodine atom comes near. Second: the methyl group and the carbon monoxide sit side by side on the metal, and the iodine sits below. Third: the methyl group has moved over to the carbon of the carbon monoxide. The new bond between the two carbon atoms is orange, and one place at the metal is empty.")
def way(c):
    page(c, FULL, H)
    r = 0.33
    for k, title in enumerate(("it arrives", "side by side", "it moves over")):
        x0 = 0.1 + 4.45 * k
        panel(c, x0, 0.65, x0 + 4.3, 6.5, title)
        rh = (x0 + 2.25, 2.65)
        elements.atom(c, rh, "Rh", r=0.55, show="symbol")
        co = (rh[0] + 0.78, rh[1] + 0.98)
        c.segment((rh[0] + 0.34, rh[1] + 0.43), (co[0] - 0.2, co[1] - 0.25), width=1.6)
        up = 1.5 * r
        elements.atom(c, (co[0] + 0.62 * up, co[1] + 0.79 * up), "O", r=r, show="mark")
        if k == 2:
            me = (co[0] - 1.02, co[1] + 0.62)
            c.segment((me[0] + 0.25, me[1] - 0.16), (co[0] - 0.25, co[1] + 0.16), color=NEWBOND, width=4.0, layer=MARK)
            hs = (60, 125, 190)
            c.circle((rh[0] - 0.78, rh[1] + 0.92), 0.3, color=GREY, width=1.2, dash="dashed")
            words(c, x0 + 0.55, rh[1] + 0.35, "free", colour="mutedtext")
        elif k == 1:
            me = (rh[0] - 0.78, rh[1] + 0.98)
            c.segment((rh[0] - 0.34, rh[1] + 0.43), (me[0] + 0.2, me[1] - 0.25), width=1.6)
            hs = (60, 130, 200)
            c.path([(me[0] + 0.45, me[1] + 0.42), (rh[0], me[1] + 0.68), (co[0] - 0.35, co[1] + 0.28)], smooth=True, color=NEWBOND, width=1.8, arrow="->", layer=MARK)
        else:
            me = (x0 + 1.0, 4.55)
            hs = (30, 110, 190)
            ii = (me[0] - 0.1, me[1] - 0.68)
            elements.atom(c, ii, "I", r=0.42, show="symbol")
            arrow(c, [(me[0] + 0.5, me[1] - 0.45), (rh[0] - 0.45, rh[1] + 0.6)], colour="ink")
        if k:
            c.segment((rh[0] - 0.42, rh[1] - 0.38), (rh[0] - 0.75, rh[1] - 0.68), width=1.6)
            elements.atom(c, (rh[0] - 0.98, rh[1] - 0.9), "I", r=0.42, show="symbol")
        for h in hs:
            elements.atom(c, (me[0] + 1.35 * r * math.cos(math.radians(h)), me[1] + 1.35 * r * math.sin(math.radians(h))), "H", r=0.62 * r, show="mark")
        elements.atom(c, me, "C", r=r, show="mark")
        elements.atom(c, co, "C", r=r, show="mark")
    says(c, 13.3, 0.25, "drawn as an idea, not all partners are shown")
