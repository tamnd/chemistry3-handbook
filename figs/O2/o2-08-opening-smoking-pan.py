"""O2, Chapter 8, fig:mic-opening. A pan with a blue haze, an open window, and the molecule that stings."""

from _o2_08 import FULL, chain, figure, math, np, page, panel, say

H = 2.6


@figure("o2-08-opening-smoking-pan", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left, a black pan stands on a cooker that is switched off, and a blue haze rises from it to an open window. Right, in a field of its own, one molecule of the haze in letters: CH2, a double line, CH, a line, CH with a double line to O.")
def opening(c):
    page(c, FULL, H)
    c.polygon([(0.2, 0.2), (7.4, 0.2), (7.4, 1.3), (0.2, 1.3)], fill="#D9DDE2", color="muted", width=0.8)
    for x in (1.0, 1.7, 2.4):
        c.circle((x, 0.75), 0.2, fill="white", color="muted", width=0.8)
        c.segment((x, 0.75), (x, 0.93), color="ink", width=1.1)
    c.polygon([(5.35, 3.1), (7.2, 3.1), (7.2, 6.3), (5.35, 6.3)], fill="#E6F0F7", color="ink", width=1.0)
    c.polygon([(5.35, 3.1), (4.7, 2.8), (4.7, 6.1), (5.35, 6.3)], fill="#F4F8FB", color="ink", width=1.0)
    c.segment((5.35, 4.7), (7.2, 4.7), color="muted", width=0.8)
    c.polygon([(1.2, 1.38), (4.0, 1.38), (4.25, 2.1), (0.95, 2.1)], fill="#2B2F36", color=None)
    c.polygon([(4.15, 1.85), (6.4, 2.12), (6.4, 2.3), (4.2, 2.08)], fill="#2B2F36", color=None)
    c.segment((1.05, 2.1), (4.15, 2.1), color="#D9B24A", width=3)
    for k, x in enumerate((1.5, 2.2, 2.9, 3.6)):
        t = np.linspace(0, 1, 50)
        for w, colour in ((9, "#DCE5F1"), (4, "#BACBE2")):
            c.path([(x + 0.55 * s * s * (k + 0.4) + 0.2 * math.sin(7 * s + k), 2.3 + s * (2.3 + 0.35 * k)) for s in t], color=colour, width=w)
    panel(c, 7.9, 0.2, 13.4, 6.35)
    say(c, 10.65, 5.85, "one molecule of the haze")
    chain(c, "C = C C(=O)", 10.65, 3.35, 1.5, shade=False, letters=[1, 2, 3])
    say(c, 10.65, 0.75, "propenal", "mutedtext")
