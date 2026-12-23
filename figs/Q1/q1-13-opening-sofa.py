"""Q1, Chapter 13, fig:scf-opening. Two people carry a sofa through a dark room, and the steps get smaller."""
from _q1_13 import BACK, FILL, FULL, MAIN, MARK, lines, np, page, pl

from chb.figlib import figure

DARK, PALE, WARM = "#1F2937", "#CBD5E1", "#D97706"
AT = [3.3, 5.7, 6.7, 7.1]          # the middle of the sofa after each step


def sofa(c, x, y, color, fill=None, dash="solid", layer=FILL, width=1.0):
    """A sofa seen from the front, 3.6 cm wide, with its feet at the height y."""
    for a, b, u, v in ((-1.45, 0.62, 1.45, 1.35), (-1.45, 0.14, 1.45, 0.66), (-1.8, 0.14, -1.35, 1.0), (1.35, 0.14, 1.8, 1.0)):
        c.rounded_rect(x + a, y + b, x + u, y + v, 0.12, color=color, fill=fill, width=width, dash=dash, layer=layer)
    for u in (-1.5, 1.5):
        c.segment((x + u, y), (x + u, y + 0.14), color=color, width=1.6, dash=dash, layer=layer)
    if fill:
        c.segment((x, y + 0.66), (x, y + 1.32), color=color, width=0.7, layer=layer)


@figure("q1-13-opening-sofa", size=(FULL, 2.5), kind="story",
        alt="Two people in a dark room hold a sofa between them, one at each end. Three dashed outlines at the left show where the sofa was after the first three steps. "
            "The outlines lie closer and closer together: the first step is long, the next ones are shorter, and with step four the sofa stands still.")
def scene(c):
    page(c, FULL, 2.5)
    c.rounded_rect(0.1, 0.95, 13.36, 6.25, 0.15, color=None, fill=DARK, layer=BACK)
    c.segment((0.1, 1.7), (13.36, 1.7), color="#64748B", width=0.8, layer=BACK)
    # a window with a little light, so that the room is dark and not black
    c.polygon([(10.9, 3.9), (12.5, 3.9), (12.5, 5.6), (10.9, 5.6)], color="#94A3B8", fill="#334155", width=1.0, layer=BACK)
    c.segment((11.7, 3.9), (11.7, 5.6), color="#94A3B8", width=0.8, layer=BACK)
    c.segment((10.9, 4.75), (12.5, 4.75), color="#94A3B8", width=0.8, layer=BACK)
    c.circle((12.15, 5.2), 0.17, color=None, fill="#FDE68A", layer=BACK)
    y = 1.95
    steps = np.diff(AT)
    assert all(a > 2 * b for a, b in zip(steps, steps[1:], strict=False))
    for x in AT[:-1]:
        sofa(c, x, y, "#94A3B8", dash="dashed", layer=BACK, width=0.8)
    x = AT[-1]
    sofa(c, x, y + 0.2, "#7C2D12", fill=WARM)
    pl.person(c, (x - 2.45, 1.7), h=2.5, arm=-28, color=PALE)
    # the person at the right looks to the left: the same drawing, seen in a mirror
    n = len(c.items)
    pl.person(c, (0, 1.7), h=2.5, arm=-28, color=PALE)
    for it in c.items[n:]:
        it["pts"] = np.asarray(it["pts"], float) * (-1, 1) + (x + 2.45, 0)
        if it.get("circle"):
            (u, v), r = it["circle"]
            it["circle"] = (np.array([x + 2.45 - u, v]), r)
    lines(c, (4.65 + 0.05) / 2, 5.6, "Where is the other one?", color=PALE)
    c.text((x + 1.9, 5.6), "And where is she?", color=PALE)
    for i, u in enumerate(AT):
        c.segment((u, 0.95), (u, 1.12), color="ink", width=0.9)
        c.text((u, 0.62), str(i + 1), color="ink")
    for u, v in zip(AT, AT[1:], strict=False):
        c.path([(u + 0.18, 0.62), (v - 0.14, 0.62)], color="muted", width=0.8, arrow="->" if v - u > 0.8 else "", layer=MAIN)
    c.text((1.5, 0.62), "after step", color="muted")
    c.text((10.2, 0.62), "nobody has to move any more", color="muted")
    c.circle((x, 0.62), 0.24, color="ink", width=0.8, layer=MARK)
