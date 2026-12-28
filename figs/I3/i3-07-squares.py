"""I3, Chapter 7, Section 1: fig:oxa-vaska, fig:oxa-cards, fig:oxa-square, fig:oxa-check-can."""

from _i3 import GIFT, SHORE, bold, ce, page, panel, say, sheet
from _i3_07 import BACK, DOWN, FRONT, LETTERS, LEFT, RIGHTWARD, UP, built, flat, rows
from _i3_complex import draw
from chb.figlib import FULL, figure


@figure("i3-07-vaska-in-space", size=(FULL, 2.9), aspect="auto", kind="structure",
        alt="Vaska's complex from a crystal. Iridium in the middle of a square. Carbon monoxide on the left, chlorine on the right, a phosphorus atom with three "
            "rings of carbon in front and one behind. Above and below the square nothing stands near the metal.")
def vaska(c):
    page(c, FULL, 2.9)
    m = flat()
    near = {0} | {j for i, j in m.bonds if i == 0}
    near |= {j for i, j in m.bonds if i in near and m.atoms[j][0] == "O"}
    draw(c, (4.9, 3.6), m, 28, 24, 0.62, ("P", "Cl"), far=0, pale=[k for k in range(len(m.atoms)) if k not in near])
    x = 9.5
    say(c, x, 6.3, bold("distances from iridium"), pos="right")
    for k, (w, d) in enumerate((("to carbon", "175 pm"), ("to phosphorus", "231 pm"), ("and", "234 pm"), ("to chlorine", "237 pm"))):
        say(c, x, 5.7 - 0.52 * k, w, pos="right")
        say(c, 13.3, 5.7 - 0.52 * k, d, pos="left")
    c.segment((x, 3.8), (13.3, 3.8), color=SHORE, width=0.8)
    say(c, x, 3.4, "four in a square", pos="right")
    say(c, x, 2.9, "free above", pos="right")
    say(c, x, 2.4, "free below", pos="right")
    say(c, x, 1.4, "crystal at 120 K,", pos="right", color="mutedtext")
    say(c, x, 0.9, "without hydrogen", pos="right", color="mutedtext")


@figure("i3-07-card-before-and-after", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Two cards of a count. Before: iridium 9, chlorine 1, carbon monoxide 2, two phosphines 4, total 16, and with ions iridium one with eight d "
            "electrons. After: the same and two hydrogen 2, total 18, and iridium three with six d electrons.")
def cards(c):
    page(c, FULL, 2.45)
    old = [("iridium", "9"), (r"$\mathrm{Cl}$", "1"), (r"$\mathrm{CO}$", "2"), (r"two $\mathrm{PPh_3}$", "4")]
    sheet(c, 0.2, 6.05, bold("before"), [*old, ("", "")], w=4.6, total="16")
    sheet(c, 8.66, 6.05, bold("after"), [*old, (r"two $\mathrm{H}$", "2")], w=4.6, total="18", mark=4)
    c.arrow((5.3, 3.9), (8.1, 3.9), color=GIFT, width=1.8)
    say(c, 6.7, 4.35, r"$\mathrm{H_2}$", color=GIFT, size="large")
    say(c, 6.7, 3.4, r"$+2$", color=GIFT)
    for x, w in ((0.2, r"iridium(I), $\mathrm{d}^8$"), (8.66, r"iridium(III), $\mathrm{d}^6$")):
        c.rounded_rect(x, 0.75, x + 4.6, 1.5, 0.08, color=SHORE, width=0.9, fill="#F1F5F9")
        say(c, x + 2.3, 1.12, w)
    say(c, 6.7, 1.12, "with ions")
    say(c, 6.73, 0.3, "Nothing has left. Two single electrons came with two hydrogen atoms.", color="mutedtext")


@figure("i3-07-square-becomes-octahedron", size=(FULL, 2.4), aspect="auto", kind="structure",
        alt="Left a metal with four in a square, chlorine opposite carbon monoxide. Right a metal with six neighbours at the corners of an octahedron. "
            "The two new ones, both hydrogen, stand side by side, and the two phosphines are still opposite each other.")
def square(c):
    page(c, FULL, 2.4)
    draw(c, (2.9, 3.4), built("Ir", ("CO", LEFT), ("Cl", RIGHTWARD), ("P", FRONT), ("P", BACK)), 33, 24, 0.72, LETTERS)
    draw(c, (10.2, 3.4), built("Ir", ("CO", DOWN), ("Cl", LEFT), ("P", FRONT), ("P", BACK), ("H", UP), ("H", RIGHTWARD)), 33, 24, 0.72, LETTERS)
    c.arrow((5.9, 3.4), (7.4, 3.4), color=GIFT, width=1.8)
    say(c, 6.65, 3.85, r"$\mathrm{H_2}$", color=GIFT, size="large")
    say(c, 2.9, 0.72, bold("four in a square"))
    say(c, 2.9, 0.25, "16 electrons", color="mutedtext")
    say(c, 10.2, 0.72, bold("six in an octahedron"))
    say(c, 10.2, 0.25, "18 electrons", color="mutedtext")


@figure("i3-07-check-which-can-add", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four complexes, their totals and their d electrons. Rhodium with two CO and two iodide, 16 and 8. Chromium with six CO, 18 and 6. "
            "Zirconium with two rings and two chloride, 16 and 0. Palladium with two phosphines, 14 and 10. The last column is empty.")
def can(c):
    page(c, FULL, 1.75)
    rows(c, 0.2, 4.2, (4.6, 2.4, 2.6, 3.4), [
        ["complex", "total", "d electrons", r"can take $\mathrm{H_2}$?"], [ce("[Rh(CO)2I2]^-"), "16", "8", "_"], [ce("Cr(CO)6"), "18", "6", "_"],
        [ce("Cp2ZrCl2"), "16", "0", "_"], [ce("Pd(PR3)2"), "14", "10", "_"]], h=0.76)
