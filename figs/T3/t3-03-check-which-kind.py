"""T3, Chapter 3, fig:cta-check-kind. Four sums of formulas to put in order."""

from _t3 import GREY, page, words

from chb.figlib import figure, molecules


def draw(c, name, x, y):
    molecules.skeletal(c, molecules.structure(f"structures/{name}.yaml"), at=(x, y))


@figure("t3-03-check-which-kind", size=(5.3, 3.5), kind="structure",
        alt="Four equations in skeletal formulas. A: two lactic acid give lactide and two water. B: two ethanal give ethyl acetate. C: ethanol gives ethanal and hydrogen. D: ethyl acetate and water give ethanol, which is wanted, and acetic acid.")
def four(c):
    page(c, 5.3, 3.5)
    for a, y in zip("ABCD", (7.5, 5.0, 3.45, 1.6)):
        words(c, 0.45, y, a)
    for y in (6.15, 4.2, 2.8):
        c.segment((0.2, y), (13.2, y), color=GREY, width=0.5)
    y = 7.5
    c.text((1.7, y), "$2$")
    draw(c, "lactic-acid", 4.2, y + 0.3)
    c.arrow((5.2, y), (6.2, y), width=1.1)
    draw(c, "l-lactide", 9.9, y - 0.7)
    c.text((11.6, y), r"$+\;2\,\mathrm{H_2O}$", box=(1.7, 0.5))
    y = 5.0
    c.text((1.7, y), "$2$")
    draw(c, "ethanal", 2.4, y - 0.2)
    c.arrow((5.2, y), (6.2, y), width=1.1)
    draw(c, "ethyl-acetate", 7.0, y - 0.35)
    y = 3.45
    draw(c, "ethanol", 2.4, y - 0.2)
    c.arrow((5.2, y), (6.2, y), width=1.1)
    draw(c, "ethanal", 7.0, y - 0.2)
    c.text((11.6, y), r"$+\;\mathrm{H_2}$", box=(1.2, 0.5))
    y = 1.6
    draw(c, "ethyl-acetate", 1.1, y - 0.35)
    c.text((4.45, y), r"$+\;\mathrm{H_2O}$", box=(1.2, 0.5))
    c.arrow((5.2, y), (6.2, y), width=1.1)
    draw(c, "ethanol", 7.0, y - 0.2)
    words(c, 7.8, 0.65, "wanted")
    c.text((9.3, y), "$+$")
    draw(c, "acetic-acid", 9.9, y - 0.35)
