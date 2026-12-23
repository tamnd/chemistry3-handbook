"""S14, Chapter 11, fig:gia-layers-of-graphite. Three layers of graphite to scale, with the two distances."""

from _s14_11 import FLAT, GAP, LONE, MARK, STRUT, View, page, paint, sheet

from chb.figlib import FULL, figure


@figure("s14-11-layers-of-graphite", size=(FULL, 2.6), kind="crystal",
        alt="Three flat layers of rings of six, one over the other, seen from the side and a little from above. A short mark in the lowest layer: 142 pm from atom to atom. "
            "A long mark between two layers: 335 pm to the next layer. No line joins two layers.")
def layers_of_graphite(c):
    page(c, FULL, 2.6)
    s = 0.62
    v = View(5.4, 3.5, s, az=8, el=13)
    for k in (0, 1, 2):
        pts, links = sheet(5, 3, z=(k - 1) * GAP, shift=(0, FLAT if k == 1 else 0))
        ij = min(links, key=lambda b: 9 * sum(pts[i][1] for i in b) + 3 * abs(sum(pts[i][0] for i in b) - 1)) if k == 0 else None
        paint(c, v, pts, links, r=0.12, lines={links.index(ij): MARK} if ij else None, depth=(-7.0, 5.5))
        if ij:
            i, j = ij
            m = [(a + b) / 2 for a, b in zip(pts[i], pts[j], strict=True)]
            q = v(m)
            c.segment((q[0], q[1] - 0.12), (q[0] + 0.35, q[1] - 0.52), color=MARK, width=0.8)
            c.text((q[0] + 0.35, q[1] - 0.75), STRUT + "142 pm from atom to atom", color=MARK)
    edge = v((FLAT * 3 ** 0.5 * 2.5 + 1.0, 0, 0))[0] + 0.6
    y = [v((6, 0, (k - 1) * GAP))[1] for k in (0, 1, 2)]
    for q in y:
        c.segment((edge - 0.1, q), (edge + 0.55, q), color="muted", width=0.7)
    for a, b in zip(y, y[1:], strict=False):
        c.path([(edge + 0.3, a), (edge + 0.3, b)], color=LONE, width=1.4, arrow="<->")
        c.text((edge + 0.5, (a + b) / 2), STRUT + "335 pm", pos="right", color=LONE)
