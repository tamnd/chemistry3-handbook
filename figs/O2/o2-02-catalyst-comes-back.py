"""O2, Chapter 2, fig:add-catalyst-back. Both routes as wheels: the helper comes back after each turn."""

from _o2_02 import FULL, ROUTE, card, ce, corner, figure, math, np, page, say

H = 3.0


def wheel(c, x, y, r, colour, stops, low=24):
    """Arcs with arrow heads from stop to stop, clockwise. stops are (angle, words)."""
    n = len(stops)
    for i, (a, _) in enumerate(stops):
        b = stops[(i + 1) % n][0]
        while b >= a:
            b -= 360
        t = np.radians(np.linspace(a - (low if a == -90 else 24), b + (low if b % 360 == 270 else 24), 40))
        c.path([(x + r * math.cos(u), y + r * math.sin(u)) for u in t], color=colour, width=1.6, arrow="->")
    for a, words in stops:
        p = (x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a)))
        c.text(p, words)


@figure("o2-02-catalyst-comes-back", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two wheels. Left, with a base: the hydroxide ion is at the top, ethanal comes in, the ion with O minus is at the bottom, water comes in, the hydrate "
            "goes out, and a hydroxide ion is at the top again. Right, with an acid: the oxonium ion is at the top, ethanal comes in and water goes out, ethanal with "
            "a proton follows, water comes in, the hydrate with a proton follows, water comes in and the hydrate goes out, and an oxonium ion is at the top again.")
def back(c):
    page(c, FULL, H)
    card(c, 0.05, 0.1, 6.6, 7.5)
    card(c, 6.8, 0.1, 13.4, 7.5)
    wheel(c, 3.3, 3.65, 1.9, ROUTE["base"], [(90, ce("HO-")), (-90, r"$\mathrm{CH_3CH(OH)O^{-}}$")], 46)
    wheel(c, 10.1, 3.65, 1.9, ROUTE["acid"], [(90, ce("H3O+")), (-25, r"$\mathrm{CH_3CH{=}OH^{+}}$"), (-155, r"$\mathrm{CH_3CH(OH)OH_2^{+}}$")])
    for x, y, t, out in ((4.95, 3.75, "ethanal in", 0), (1.65, 3.95, "water in", 0), (1.65, 3.45, "hydrate out", 1)):
        c.text((x, y), r"\strut " + t, pos="left" if x > 3 else "right", gap=0, color="#B45309" if out else "ink")
    for x, y, t, out in ((13.2, 5.6, "ethanal in", 0), (13.2, 5.1, "water out", 1), (10.1, 0.95, "water in", 0), (7.0, 5.6, "water in", 0), (7.0, 5.1, "hydrate out", 1)):
        c.text((x, y), r"\strut " + t, pos="center" if x == 10.1 else "left" if x > 10 else "right", gap=0, color="#B45309" if out else "ink")
    say(c, 3.3, 6.6, "the helper: in and out at the top", colour="mutedtext")
    say(c, 10.1, 6.6, "the helper: in and out at the top", colour="mutedtext")
    corner(c, 6.5, 7.4, "base")
    corner(c, 13.3, 7.4, "acid")
