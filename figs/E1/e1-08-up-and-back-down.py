"""E1, Chapter 8, fig:lau-ladder. One portion of light goes in, a little becomes warmth, and a smaller portion comes out."""

from _e1 import page
from _e1_08 import STRUT

from chb.figlib import FULL, figure

HC = 1239.84                                                # eV nm
IN, OUT = HC / 350, HC / 430                                # eV
assert (round(IN, 2), round(OUT, 2)) == (3.54, 2.88) and round(100 * OUT / IN) == 81
SCALE = 1.35                                                # cm for one eV


@figure("e1-08-up-and-back-down", size=(FULL, 2.35), kind="energy-profile",
        alt="Two floors of energy. A long arrow goes up from the lower floor to a high step of the upper floor: ultraviolet light of 350 nm. Four short arrows go down to "
            "the lowest step of the upper floor: warmth, 19 percent. A shorter arrow goes back down: blue light of 430 nm, 81 percent.")
def ladder(c):
    page(c, FULL, 2.35)
    low, up = 0.55, 0.55 + SCALE * OUT
    top = low + SCALE * IN
    for y0 in (low, up):
        c.segment((2.6, y0), (10.6, y0), width=1.6)
        for k in range(1, 5):
            c.segment((2.6, y0 + (top - up) * k / 4), (10.6, y0 + (top - up) * k / 4), color="muted", width=0.5)
    c.arrow((4.0, low), (4.0, top), color="#6D28D9", width=2.0)
    for k in range(4):
        c.arrow((5.5 + 0.42 * k, top - (top - up) * k / 4), (5.5 + 0.42 * k, top - (top - up) * (k + 1) / 4), color="#B45309", width=1.0)
    c.arrow((8.6, up), (8.6, low), color="#1D4ED8", width=2.0)
    for x, y, words, pos in ((3.85, 2.9, ("ultraviolet light", "goes in, 350 nm"), "left"), (8.75, 2.9, ("blue light comes out,", "430 nm: 81\\% of the energy"), "right")):
        for j, t in enumerate(words):
            c.text((x, y - 0.43 * j), STRUT + t, pos=pos, gap=0)
    c.text((6.15, 3.95), STRUT + "warmth: 19\\%", halo=True)
    c.text((2.45, low), STRUT + "lower floor", pos="left", gap=0)
    c.text((2.45, up), STRUT + "upper floor", pos="left", gap=0)
