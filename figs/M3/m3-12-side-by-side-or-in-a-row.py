"""M3, Chapter 12, section 2. The same two solids under the same pull, side by side and in a row."""

# names
from _m3 import METAL, POLYMER, arrow, page, rect, says, soft, words

from chb.figlib import FILL, FULL, figure, tint
# end

H = 3.3
STIFF = 10.0                                             # how many times stiffer the grey partner is


@figure("m3-12-side-by-side-or-in-a-row", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two bars of the same size, each half of a stiff grey solid and half of a soft green one, pulled with the same force. Side by side: both get longer by the same small amount, and thick arrows show that the stiff one carries ten elevenths of the force. In a row: the stiff half hardly changes, the soft half gets much longer, and the whole stretches three times as much. The modulus is 5.5 times that of the soft solid on the left and 1.8 times on the right.")
def two_ways(c):
    page(c, FULL, H)
    up, low = (STIFF + 1) / 2, 2 / (1 + 1 / STIFF)
    full = 0.9 * low                                     # the stretch in the row is 0.9 cm in the drawing
    for k, (x, head, e) in enumerate(((3.4, "side by side", up), (10.1, "in a row", low))):
        words(c, x, 7.95, rf"\textbf{{{head}}}")
        y0, h, w = 2.5, 3.0, 1.5
        d = full / e
        for q, dx in ((0, -1.35), (1, 1.25)):
            u, t = x + dx, d * q
            if k == 0:
                rect(c, u - w / 2, y0, u, y0 + h + t, colour=METAL, width=1.0, fill=tint(METAL, 0.45), layer=FILL)
                rect(c, u, y0, u + w / 2, y0 + h + t, colour=POLYMER, width=1.0, fill=tint(POLYMER, 0.7), layer=FILL)
            else:
                soft_ = full / 2
                stiff = full / 2 / STIFF
                m = y0 + h / 2 + soft_ * q
                rect(c, u - w / 2, y0, u + w / 2, m, colour=POLYMER, width=1.0, fill=tint(POLYMER, 0.7), layer=FILL)
                rect(c, u - w / 2, m, u + w / 2, m + h / 2 + stiff * q, colour=METAL, width=1.0, fill=tint(METAL, 0.45), layer=FILL)
                t = (soft_ + stiff) * q
            if q:
                top = y0 + h + t
                if k == 0:
                    for v, share in ((u - w / 4, STIFF / (STIFF + 1)), (u + w / 4, 1 / (STIFF + 1))):
                        arrow(c, v, top, v, top + 0.35 + 0.7 * share, width=0.9 + 4.2 * share)
                        arrow(c, v, y0, v, y0 - 0.35 - 0.7 * share, width=0.9 + 4.2 * share)
                else:
                    arrow(c, u, top, u, top + 0.95, width=4.0)
                    arrow(c, u, y0, u, y0 - 0.95, width=4.0)
                c.segment((u - w / 2 - 0.35, top), (u - w / 2, top), color="mutedtext", width=0.8)
                c.segment((x - 1.35 + w / 2, y0 + h), (u - w / 2, y0 + h), color="mutedtext", width=0.8, dash="dashed")
        words(c, x - 1.35, y0 - 0.4, "before", colour="mutedtext")
        words(c, x, 0.95, rf"${{E}} = {e:.1f}\,E_\mathrm{{soft}}$")
    c.segment((6.75, 0.8), (6.75, 7.9), color="light", width=0.8)
    says(c, 13.35, 0.22, "computed for a grey partner that is ten times stiffer; the stretch is drawn too large")
