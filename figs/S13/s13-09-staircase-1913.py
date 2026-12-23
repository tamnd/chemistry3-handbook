"""S13, Chapter 9, fig:mos-staircase-1913. The plates of Moseley, as he put them together in 1913."""

from _s13 import page

from chb.figlib import FULL, MARK, figure, photo


@figure("s13-09-staircase-1913", size=(FULL, 3.58), kind="photograph",
        alt="A photograph from 1913. Ten white strips stand on black, one under the other, with the names Ca, Ti, V, Cr, Mn, Fe, Co, Ni, Cu and Brass. Each strip has two thin dark lines, and brass has four. From strip to strip the lines move to the left, as on a staircase.")
def plates(c):
    page(c, FULL, 3.58)
    w = 5.85
    x, top = 3.6, 2.54 * 3.58 - 0.75
    p = photo.show(c, photo.read("photos/moseley-staircase-1913"), w, at=(x, top), credit=False)
    low = top - 1750 * w / 1363
    c.arrow((x + 1.0, low - 0.2), (x + w - 0.2, low - 0.2), color="ink", width=0.9)
    c.text((x + w / 2, low - 0.25), "longer wave", pos="below", gap=1)
    for at, words, side in (((1070, 112), "weak line", -1), ((1240, 112), "strong line", 1)):
        q = p.p(at)
        c.segment((q[0], top), q, color="white", width=1.0, layer=MARK)
        c.segment((q[0], top), (q[0], top + 0.16), color="ink", width=1.0)
        c.label((q[0] - 0.12 * side, top + 0.3), rf"\vphantom{{lg}}\text{{{words}}}", pos="right" if side > 0 else "left", gap=0)
    for k, words in enumerate(("Photograph:", "Henry Moseley,", "public domain")):
        c.text((x + w + 0.25, low + 1.2 - 0.42 * k), words, pos="right", color="mutedtext", gap=1)
