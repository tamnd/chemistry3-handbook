"""B1, Chapter 8, fig:mmk-three-views. The plane of the light, the pocket with its sugar, and the law."""

import math

from _b1 import PROTEIN, STRUT, page
from _b1_08 import enzyme, guest, law, line, say
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("b1-08-three-views-invertase", size=(FULL, 2.35), kind="three-views",
        alt="Three views. Left, a glass tube with clear sugar water in a beam of yellow light, and a round scale on which the needle goes from the right side at the start to a little left of the "
            "middle at the end. Middle, three enzymes: an empty one with a sucrose above it, one with the sucrose in its pocket, and one that lets go a glucose and a fructose. "
            "Right, a curve that rises and becomes flat, and the law r equals r max times S over K M plus S.")
def draw(c):
    page(c, FULL, 2.35)
    # to see: the beam, the tube, the scale
    y = 4.75
    c.polygon([(0.75, y - 0.1), (4.0, y - 0.1), (4.0, y + 0.1), (0.75, y + 0.1)], fill="#FDE68A", color=None)
    c.circle((0.5, y), 0.25, n=40, fill="#FBBF24", color="#B7791F", width=0.8)
    c.polygon([(1.15, y - 0.32), (3.35, y - 0.32), (3.35, y + 0.32), (1.15, y + 0.32)], fill="#E6F1F8", color="#64748B", width=1.2, opacity=0.8)
    c.segment((1.15, y), (3.35, y), color="#F5C542", width=2.2)
    say(c, (2.25, y + 0.32), "sugar water", "above", gap=2)
    x0, y0, r = 2.25, 1.75, 1.45
    c.polygon([(x0 + r * math.cos(math.radians(a)), y0 + r * math.sin(math.radians(a))) for a in range(0, 181, 3)], fill="#FFFFFF", color="ink", width=1.1)
    for a in range(15, 180, 15):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((x0 + (r - 0.13) * u[0], y0 + (r - 0.13) * u[1]), (x0 + r * u[0], y0 + r * u[1]), color="muted", width=0.8)
    for turn, word, dash, side in ((56, "start", "solid", "right"), (-18, "end", "dashed", 110)):
        a = math.radians(90 - turn)
        p = (x0 + 0.98 * r * math.cos(a), y0 + 0.98 * r * math.sin(a))
        c.arrow((x0, y0), p, width=1.5, dash=dash)
        say(c, p, word, side, gap=4)
    c.circle((x0, y0), 0.08, n=24, fill="ink", color=None)
    # to think: in, there, out
    X, Y, R = 6.55, 3.2, 0.95
    for k, kind in enumerate((None, "S", None)):
        v = 4.95 - 1.75 * k
        enzyme(c, X - 0.55, v, 0.72, 0, kind)
        if k == 0:
            guest(c, X + 1.05, v, 0.72, "S", 0)
            c.arrow((X + 0.65, v + 0.42), (X + 0.05, v + 0.42), color="muted", width=1.0)
        if k == 2:
            guest(c, X + 0.75, v + 0.22, 0.72, "G", 10)
            guest(c, X + 1.35, v - 0.2, 0.72, "F", 40)
            c.arrow((X + 0.05, v + 0.45), (X + 0.65, v + 0.62), color="muted", width=1.0)
        if k:
            c.arrow((X - 0.55, v + 1.0), (X - 0.55, v + 0.78), color="muted", width=1.0)
    say(c, (X + 1.55, 4.95 - 1.75 + 0.2), "sucrose", "center")
    # to write: the curve and the law
    x1, y1, w, h = 9.35, 2.55, 3.4, 2.65
    c.path([(x1, y1 + h + 0.2), (x1, y1), (x1 + w, y1)], width=1.1)

    def at(p, q):
        return x1 + w * p / 6, y1 + h * q
    line(c, at, law, 0, 6, PROTEIN, 2.2, power=1.5)
    c.segment(at(0, 1), at(6, 1), color="muted", width=0.8, dash="dashed")
    c.path([at(0, 0.5), at(1, 0.5), at(1, 0)], color="muted", width=0.8, dash="dashed")
    c.text(at(6, 1), r"$r_\mathrm{max}$", pos="above", gap=3)
    c.text(at(1, 0), r"$K_\mathrm{M}$", pos="below", gap=3)
    c.text((x1 + w / 2, 1.35), r"$r = \displaystyle\frac{r_\mathrm{max}[\mathrm{S}]}{K_\mathrm{M}+[\mathrm{S}]}$")
    for a, word in ((x0, "to see"), (X, "to think"), (x1 + w / 2, "to write")):
        c.text((a, 0.3), STRUT + word, color="mutedtext")
