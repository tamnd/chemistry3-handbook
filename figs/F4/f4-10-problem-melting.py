"""F4, Chapter 10, fig:rin-problem-melting. Melting points of twelve benzene rings with two groups, a line for each family."""

from _f4_ring import COUNT, MARK, MINUS, page
from chb.figlib import FULL, figure

ROOM = 25
MOVED = {(1, 0): 0.26, (1, 1): -0.2, (2, 0): 0.08, (2, 2): 0.31, (3, 1): -0.12, (3, 2): 0.14}      # numbers that would touch, by family and form
# degrees Celsius for 1,2 and 1,3 and 1,4, from the PubChem records of the twelve substances
FAMILIES = (("xylenes", (-25, -48, 13)), ("dichlorobenzenes", (-17, -25, 53)), ("cresols", (31, 12, 35)),
            ("hydroxybenzoic acids", (159, 202, 215)))
INKS = ((COUNT, "1,2"), (MARK, "1,3"), (MINUS, "1,4"))
assert all(max(v) == v[2] for _, v in FAMILIES) and [min(v) == v[1] for _, v in FAMILIES] == [True, True, True, False]
assert sum(t > ROOM for _, v in FAMILIES for t in v) == 6


def across(t):
    """The place of a temperature on the page."""
    return 4.3 + 8.6 * (t + 60) / 290


def sign(c, k, p, r=0.13):
    """A disc for 1,2, a square for 1,3 and a triangle for 1,4, so that the form tells it too."""
    x, y = p
    if k == 0:
        c.circle(p, r, n=36, fill=INKS[0][0], color="white", width=0.7)
        return
    s = 0.9 * r
    pts = [(x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s)]
    if k == 2:
        pts = [(x - 1.15 * r, y - 0.8 * r), (x + 1.15 * r, y - 0.8 * r), (x, y + 1.15 * r)]
    c.polygon(pts, fill=INKS[k][0], color="white", width=0.7)


@figure("f4-10-problem-melting", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A temperature line for each of four families, from -60 to 230 degrees Celsius. Xylenes: 1,2 at -25, 1,3 at -48, 1,4 at 13. "
            "Dichlorobenzenes: -17, -25, 53. Cresols: 31, 12, 35. Hydroxybenzoic acids: 159, 202, 215. A dashed line marks 25 degrees.")
def problem_melting(c):
    page(c, FULL, 2.2)
    low, top = 0.95, 4.55
    for t in range(-50, 201, 50):
        c.segment((across(t), low), (across(t), top), color="#E2E8F0", width=0.7)
        c.label((across(t), low - 0.27), f"{t}", pos="center", color="mutedtext", size="footnotesize")
    c.text((across(75), 0.2), r"\strut melting point in °C", color="mutedtext")
    c.segment((across(ROOM), low), (across(ROOM), top), color="muted", width=0.9, dash="dashed")
    for i, (name, values) in enumerate(FAMILIES):
        y = 3.95 - 0.8 * i
        c.text((4.0, y), rf"\strut {name}", pos="left", gap=0)
        c.segment((across(-60), y), (across(230), y), color="muted", width=0.7)
        for k, t in enumerate(values):
            sign(c, k, (across(t), y))
            c.label((across(t) + MOVED.get((i, k), 0), y + 0.33), f"{t}", pos="center", color=INKS[k][0], size="scriptsize")
    for k, (ink, words) in enumerate(INKS):
        sign(c, k, (across(75) + 1.5 * k, 5.15))
        c.text((across(75) + 1.5 * k + 0.22, 5.15), rf"\strut {words}", pos="right", gap=0, color=ink)
    c.text((across(ROOM), 4.85), r"\strut 25 °C", color="mutedtext")
