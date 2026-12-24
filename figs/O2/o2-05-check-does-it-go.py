"""O2, Chapter 5, fig:acy-check-goes. Five acyl compounds, each with a partner: does it go down the ladder?"""
# left out on purpose: names of the reagents of a class. The drawing has R and the direction only

from _o2_05 import OUT, page, panel, short, words

from chb.figlib import FULL, figure

H = 3.0


@figure("o2-05-check-does-it-go", size=(FULL, H), aspect="auto", kind="structure",
        alt="Five frames, each with a general formula, a plus sign, a partner and a question mark. A: R-CO-SR and ammonia. B: R-CO-NH2 and ethanol. C: R-CO-O-CO-R and "
            "water. D: R-CO-OR and a thiol, RSH. E: R-CO-OR and a chloride ion.")
def five(c):
    page(c, FULL, H)
    items = (("A", "thioester", "ammonia", r"$\mathrm{NH_3}$"), ("B", "amide", "ethanol", r"$\mathrm{C_2H_5OH}$"), ("C", "anhydride", "water", r"$\mathrm{H_2O}$"),
             ("D", "ester", "a thiol", r"$\mathrm{RSH}$"), ("E", "ester", "chloride ion", r"$\mathrm{Cl^-}$"))
    for k, (letter, kind, by, f) in enumerate(items):
        x0, y0 = (0.05 + 4.5 * k, 3.95) if k < 3 else (2.3 + 4.5 * (k - 3), 0.1)
        panel(c, x0, y0, x0 + 4.35, y0 + 3.55)
        words(c, x0 + 0.35, y0 + 3.15, r"\textbf{" + letter + "}")
        short(c, kind, x0 + 0.25, y0 + 1.75, OUT, bond=0.68)
        words(c, x0 + 2.45, y0 + 1.6, "+")
        words(c, x0 + 3.4, y0 + 1.6, f)
        words(c, x0 + 3.4, y0 + 1.05, by, "muted")
        words(c, x0 + 2.45, y0 + 0.4, "?", "accent")
