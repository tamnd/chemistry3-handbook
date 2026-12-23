"""A2, Chapter 2, fig:mas-three-views. The peak on the screen, the ions on their way, and the energy of each."""

from _a2_02 import FULL, GREY, MASS, STRUT, Sheet, balls, figure, page, plus, record, tint


@figure("a2-02-three-views-weighing", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three frames. What you see: a screen with the bars of propane, the tallest at 29 and the last tall one at 44. What the "
            "particles do: in an empty tube a piece with two carbon atoms flies ahead, and the whole molecule follows, both with a "
            "plus. What the symbols say: half the mass times the square of the speed is the charge times the voltage; at 3000 volts "
            "each ion has 3000 electronvolts, and the lighter one is faster.")
def three_views(c):
    page(c, FULL, 2.75)
    for k, words in enumerate(("What you see", "What the particles do", "What the symbols say")):
        x0 = 0.05 + 4.52 * k
        c.rounded_rect(x0, 0.05, x0 + 4.32, 6.3, 0.15, color=GREY, width=0.8, fill="white")
        c.text((x0 + 2.16, 6.62), STRUT + words)
    c.rounded_rect(0.3, 0.75, 4.12, 5.7, 0.2, color="#334155", width=1.6, fill="#F8FAFC")
    s = Sheet(c, (0.65, 3.85, 1.95, 5.2), 24, 47, "mass", (29, 44), "$m/z$", MASS, mark=False)
    for at, h in record("PROPANE", 3):
        s.bar(at, h / 100, width=1.9)
    c.rounded_rect(4.77, 2.1, 8.69, 4.95, 0.12, color="#64748B", width=1.6, fill="#F8FAFC")
    balls(c, "propane", 5.65, 3.0, 0.34, turn=20, tilt=25)
    plus(c, 5.05, 3.6, 0.17, colour=MASS)
    c.arrow((6.65, 3.0), (7.4, 3.0), color=MASS, width=1.6)
    balls(c, "propane", 7.0, 4.15, 0.34, turn=20, tilt=25, only=(0, 1))
    plus(c, 6.42, 4.6, 0.17, colour=MASS)
    c.arrow((7.62, 4.05), (8.55, 4.05), color=MASS, width=1.6)
    c.text((6.73, 5.6), STRUT + "29 u is ahead", color=MASS)
    c.text((6.73, 1.55), STRUT + "44 u comes later", color=MASS)
    c.text((6.73, 0.75), STRUT + "no air in the tube", color="mutedtext")
    c.text((11.25, 5.0), STRUT + r"$\tfrac{1}{2}\,m v^2 = z e U$", size="large")
    c.segment((9.5, 4.25), (13.0, 4.25), color=GREY, width=0.5)
    c.text((11.25, 3.65), STRUT + "$U$ = 3000 V, $z$ = 1:")
    c.text((11.25, 3.05), STRUT + "3000 eV for each ion")
    c.text((11.25, 1.95), STRUT + "small $m$, large $v$", color=MASS)
    c.text((11.25, 1.35), STRUT + "large $m$, small $v$", color=MASS)
