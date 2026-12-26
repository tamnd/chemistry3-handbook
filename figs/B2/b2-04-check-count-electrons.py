"""B2, Chapter 4, fig:nad-check-count. Three reactions with a gap each."""

from _b2_04 import LABEL, SMALL, page, say, tray
from chb.figlib import FULL, figure

H = 2.4


@figure("b2-04-check-count-electrons", size=(FULL, H), kind="drawing",
        alt="Three rows. First: lactate becomes pyruvate, and a question mark stands before NAD plus above the arrow. Second: ethanol and water "
            "become acetate and three hydrogen ions, with a question mark before NAD plus. Third: fumarate becomes succinate, with a question mark "
            "alone above the arrow.")
def draw(c):
    page(c, FULL, H)
    rows = [("lactate", "pyruvate", r"+ $\mathrm{H^+}$", 1), (r"ethanol + $\mathrm{H_2O}$", "acetate", r"+ 3 $\mathrm{H^+}$", 1), ("fumarate", "succinate", "", 0)]
    for k, (a, b, plus, trays) in enumerate(rows):
        y = 5.0 - 1.95 * k
        say(c, 0.4, y, r"\textbf{" + str(k + 1) + "}", "center")
        say(c, 4.3, y, a, "left")
        c.arrow((4.6, y), (8.7, y), width=1.2)
        say(c, 9.0, y, b + (" " + plus if plus else ""), "right")
        c.rounded_rect(5.25 if trays else 6.4, y + 0.22, 5.75 if trays else 6.9, y + 0.72, 0.08, color=LABEL, width=1.1, fill="white")
        say(c, 5.5 if trays else 6.65, y + 0.47, "?", color=LABEL)
        if trays:
            tray(c, 6.15, y + 0.47, False, False, 0.22, "")
            say(c, 6.5, y + 0.47, r"$\mathrm{NAD^+}$", "right")
        else:
            say(c, 6.65, y - 0.4, "fills a tray, or empties one?", color="mutedtext", size=SMALL)
