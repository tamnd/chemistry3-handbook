"""M3, Chapter 2, Summary. Six scales with their word, their length and an instrument."""

# names
from _m3 import page, says, words
from _m3_02 import window

from chb.figlib import FULL, figure
# end

H = 1.95


@figure("m3-02-summary-scales", size=(FULL, H), kind="drawing",
        alt="Six small pictures in a row, from left to right a spoon, scratches, a net of grains, a small round guest, rows of atoms at a border, and cells of iron. Under each stand a word, a length and an instrument.")
def draw(c):
    page(c, FULL, H)
    S = 1.95
    for i, (k, what) in enumerate(((0, ("part", "10 cm", "eye, ruler")), (2, ("surface", "1 mm", "lens")), (3, ("grains", "0.05 mm", "light")),
                                   (5, ("phase, pore", "1 µm", "electrons")), (7, ("border", "0.6 nm", "electrons")), (8, ("cell", "0.287 nm", "X-rays")))):
        x = 0.2 + 2.22 * i
        window(c, k, x, 2.75, S, small=False)
        for j, w in enumerate(what):
            words(c, x + S / 2, 2.35 - 0.45 * j, w, colour="ink" if j != 1 else "mutedtext")
    says(c, 13.35, 0.4, "drawn, lengths rounded")
