"""E3, Chapter 8. A fresh cut in three views."""

from _e3_08 import BRIGHT, BROWN, FILL, FULL, GREY, INK, PURPLE, atom, bent, figure, oxygen, page, panel, side, words


@figure("e3-08-three-views-red-meat", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three panels. Left, a cut with a bright red rim and a purple middle. In the middle, the ring from the side with a "
             "molecule of oxygen that comes to the iron. Right, the symbols: Mb plus O2 in a balance with MbO2, and MbO2 going "
             "slowly to metMb with iron three plus.")
def three_views_red_meat(c):
    page(c, FULL, 2.75)
    for (a, b), name in zip(((0.15, 3.75), (4.05, 8.45), (8.75, 13.3)), ("what you notice", "what the molecules do", "how we write it"), strict=True):
        panel(c, a, 0.2, b, 6.2)
        words(c, (a + b) / 2, 6.55, name)
    c.rounded_rect(0.6, 2.1, 3.3, 4.7, 0.3, fill=PURPLE, color=INK, width=0.9, layer=FILL)
    c.rounded_rect(0.6, 4.25, 3.3, 4.75, 0.2, fill=BRIGHT, color=INK, width=0.9, layer=FILL)
    words(c, 1.95, 5.2, "red outside")
    words(c, 1.95, 1.6, "purple inside")
    words(c, 1.95, 0.7, "a cut of beef")
    side(c, 6.25, 3.0, 1.15, "O2")
    oxygen(c, 5.1, 5.2, 0.17, 30)
    oxygen(c, 7.75, 5.4, 0.17, -20)
    bent(c, (5.35, 5.05), (5.95, 4.35), 0.12, GREY)
    words(c, 6.25, 0.7, "oxygen sits on the iron")
    atom(c, 11.0, 5.0, r"Mb + O_2 \rightleftharpoons MbO_2")
    words(c, 11.0, 4.45, "purple \\hspace{1.3em} red", color="mutedtext")
    atom(c, 11.0, 3.1, r"MbO_2 \rightarrow metMb")
    words(c, 11.0, 2.55, "red \\hspace{1.6em} brown", color="mutedtext")
    atom(c, 11.0, 1.75, r"Fe^{2+} \rightarrow Fe^{3+}")
    words(c, 11.0, 0.7, "a balance, and a loss")
