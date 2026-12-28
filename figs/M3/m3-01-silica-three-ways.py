"""M3, Chapter 1, Section 4. The same formula with order, without order, and round holes."""

# names
import math

from _m3 import LINE, page, rect, says, words
from _m3_01 import comb, draw_net, loose, net, relaxed
from _micro import cells

from chb.figlib import BACK, FULL, figure, tint
# end

H = 2.75


@figure("m3-01-silica-three-ways", size=(FULL, H), kind="particles",
        alt="Three windows with a flat net of silicon and oxygen. In quartz the net has equal rings in order. In silica glass the rings are uneven. In silica gel the net without order runs round white holes 2.4 nanometres wide, and the window is four times as wide.")
def draw(c):
    page(c, FULL, H)
    s, S = 13.4 / 3, 3.7
    for k, (name, what) in enumerate((("quartz", "keeps the time in a watch"), ("silica glass", "clear, in any shape"), ("silica gel", "takes water from the air"))):
        x0, y0 = 0.1 + s * k + (s - S) / 2, 1.85
        words(c, x0 + S / 2, y0 + S + 0.65, rf"\textbf{{{name}}}")
        words(c, x0 + S / 2, y0 + S + 0.27, what, colour="mutedtext")
        wide = (2.6, 2.6, 10.4)[k]                        # the width of the window in nanometres
        d = 0.31 * S / wide                               # silicon to silicon, 0.31 nm
        rect(c, x0, y0, x0 + S, y0 + S, colour=LINE, width=1.1, fill="#ffffff", layer=BACK)
        if k == 0:
            spots, pairs = net(cells(comb(d, S, S), S + 2 * d, S + 2 * d), S, S)
        else:
            holes = [(0.75, 0.85), (2.1, 0.55), (3.15, 1.35), (1.75, 1.75), (0.6, 2.25), (2.85, 2.75), (1.55, 3.05)] if k == 2 else []
            keep = lambda x, y, holes=holes: all(math.dist((x, y), h) > 1.2 / wide * S for h in holes)
            spots, pairs = relaxed(*net(cells(loose(d, S, S, seed=21), S + d, S + d), S, S, keep=keep), d, S, S)
            for h in holes:
                c.circle((x0 + h[0], y0 + h[1]), 1.2 / wide * S - 0.03, fill=tint("#1D4ED8", 0.9), color=None, width=0, layer=BACK)
        draw_net(c, x0, y0, spots, pairs, oxygen=0.07 if k < 2 else 0, silicon=0.085 if k < 2 else 0.028, width=0.8 if k < 2 else 0.7)
        bar = (0.5, 0.5, 2.4)[k]
        x, y = x0 + S / 2 - bar / wide * S / 2, y0 - 0.25
        c.path([(x, y), (x + bar / wide * S, y)], color="ink", width=2.0)
        words(c, x0 + S / 2, y0 - 0.55, rf"{bar} nm" + (", one hole" if k == 2 else ""))
    words(c, 0.25, 0.68, "dots silicon, rings oxygen; each net is flat, so the fourth oxygen is left out", pos="right", gap=0, colour="mutedtext")
    says(c, 13.35, 0.25, "model, the nets by a program")
