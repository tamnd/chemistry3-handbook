"""B2, Chapter 10, fig:rsp-check-oxygen. Five lines of books for oxygen."""

from _b2_10 import card, page, say
from chb.figlib import FULL, figure

H = 2.4


@figure("b2-10-check-oxygen", size=(FULL, H), kind="drawing",
        alt="Five lines. A: oxygen and one electron give superoxide. B: oxygen, two electrons and two hydrogen ions give hydrogen peroxide. C: "
            "oxygen, four electrons and four hydrogen ions give two water. D: two superoxides and two hydrogen ions give oxygen and hydrogen "
            "peroxide. E: hydrogen peroxide and two hydrogen ions give two water.")
def draw(c):
    page(c, FULL, H)
    card(c, 1.6, 0.35, 12.0, 5.75)
    rows = ((r"$\mathrm{O_2 + e^-}$", r"$\mathrm{O_2^{\,\bullet -}}$"),
            (r"$\mathrm{O_2 + 2\,e^- + 2\,H^+}$", r"$\mathrm{H_2O_2}$"),
            (r"$\mathrm{O_2 + 4\,e^- + 4\,H^+}$", r"$\mathrm{2\,H_2O}$"),
            (r"$\mathrm{2\,O_2^{\,\bullet -} + 2\,H^+}$", r"$\mathrm{O_2 + H_2O_2}$"),
            (r"$\mathrm{H_2O_2 + 2\,H^+}$", r"$\mathrm{2\,H_2O}$"))
    for k, (a, b) in enumerate(rows):
        y = 5.1 - 1.02 * k
        say(c, 2.3, y, r"\textbf{" + "ABCDE"[k] + "}")
        say(c, 7.1, y, a, "left")
        c.arrow((7.4, y), (8.5, y), width=1.2)
        say(c, 8.8, y, b, "right")
