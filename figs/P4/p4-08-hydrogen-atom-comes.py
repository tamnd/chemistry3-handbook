"""P4, Chapter 8, fig:pas-hydrogen-atom-comes. The energy along the way for H + H2 with the lowest states of the valley and of the pass."""

from _p4_08 import FULL, INK, PASS, SMALL, TOP, USED, WAY, WAY_E, WAY_S, frame, np, page, text

from chb.figlib import figure

H = 2.95
HILL, IN_VALLEY, AT_PASS = 40.2, 26.34, 22.95            # kJ/mol: the published surface, half a quantum of H2, and of the three swings at the pass
E0 = HILL + AT_PASS - IN_VALLEY
assert round(E0, 1) == 36.8


@figure("p4-08-hydrogen-atom-comes", size=(FULL, H), kind="energy-profile",
        alt="A curve of energy with one top at 40.2 kilojoules per mole. Short lines stand 26.3 above the valleys on both sides, and one stands 23.0 above the top. An arrow from the level of the "
            "valley to the level of the pass is marked 36.8.")
def comes(c):
    page(c, FULL, H)
    f = frame(c, (-150, 150), (0, 72), (1.15, 0.6, 11.9, 6.6))
    f.axes("", "E", "", r"\mathrm{kJ/mol}", xticks=(), yticks=(0, 20, 40, 60), over=0.25)
    text(c, 12.1, 0.6, "way", INK, "right", gap=3)
    keep = np.abs(WAY_S) <= 150
    f.curve((WAY_S[keep], WAY_E[keep] * HILL / TOP), color=WAY, width=2.0)
    for x0, x1 in ((-148, -95), (95, 148)):
        c.segment(f(x0, IN_VALLEY), f(x1, IN_VALLEY), color=USED, width=2.0)
    c.segment(f(-26, HILL + AT_PASS), f(26, HILL + AT_PASS), color=PASS, width=2.0)
    c.segment(f(-95, IN_VALLEY), f(-52, IN_VALLEY), color="muted", width=0.7, dash="dashed")
    c.segment(f(-60, HILL + AT_PASS), f(-26, HILL + AT_PASS), color="muted", width=0.7, dash="dashed")
    c.arrow(f(-56, IN_VALLEY), f(-56, HILL + AT_PASS), color=INK, width=1.4, both=True)
    c.text(f(-56, 48), r"$E_0 = 36.8$", pos="left", gap=5, color=INK)
    c.arrow(f(-122, 2), f(-122, IN_VALLEY), color=USED, width=1.0, both=True)
    c.text(f(-122, 14), "26.3", pos="left", gap=4, color=USED)
    c.arrow(f(0, HILL), f(0, HILL + AT_PASS), color=PASS, width=1.0, both=True)
    c.text(f(0, 52), "23.0", pos="right", gap=4, color=PASS)
    c.text(f(0, HILL), "40.2", pos="below", gap=5, color=WAY)
    c.text(f(26, HILL + AT_PASS), r"lowest state at the pass", pos="right", gap=5, size=SMALL, color=PASS)
    c.text(f(121, IN_VALLEY), r"lowest state of H$_2$", pos="above", gap=4, size=SMALL, color=USED)
    text(c, *f(-121, -5.0), "H and H$_2$", INK, "center", size=SMALL)
    text(c, *f(121, -5.0), "H$_2$ and H", INK, "center", size=SMALL)
