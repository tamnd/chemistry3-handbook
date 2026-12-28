"""M3, Chapter 2, Section 2.1. Twelve lengths on a line of powers of ten."""

# names
import math

from _m3 import GREY, METAL, page, rect, says, words

from chb.figlib import BACK, FILL, FULL, MARK, figure, tint
# end

H = 2.65


@figure("m3-02-ladder-of-lengths", size=(FULL, H), kind="graph",
        alt="A line of lengths from 0.1 nm to 10 cm in steps of ten. Twelve things stand on it, from an atom of iron with 0.25 nm to a spoon with 10 cm. The part from 0.6 nm to about 1 mm is shaded as the home of the microstructure.")
def draw(c):
    page(c, FULL, H)
    def at(m):
        return 0.75 + 1.32 * (math.log10(m) + 10)

    for p in range(-10, 0):
        x = at(10.0**p)
        c.segment((x, 3.17), (x, 3.43), width=1.0)
    for p, w in ((-10, "0.1 nm"), (-9, "1 nm"), (-6, "1 µm"), (-3, "1 mm"), (-2, "1 cm"), (-1, "10 cm"), (-8, "10 nm"), (-7, "0.1 µm"), (-5, "10 µm"), (-4, "0.1 mm")):
        words(c, at(10.0**p), 2.93, w, colour="mutedtext")
    rect(c, at(10.0**p) - 0.5, 2.75, at(10.0**p) + 0.5, 3.11, colour=None, width=0, fill="#FFFFFF", layer=FILL)
    c.path([(0.4, 3.3), (13.2, 3.3)], arrow="->", width=1.4)
    rect(c, at(0.6e-9), 3.17, at(1e-3), 3.43, colour=None, width=0, fill=tint(METAL, 0.6), layer=BACK)
    UP = ((0.25e-9, 0.8, ["atom of iron", "0.25 nm"]), (0.6e-9, 2.95, ["border", "0.6 nm"]), (0.35e-6, 5.0, ["layer in pearlite", "0.35 µm"]),
          (30e-6, 7.45, ["grain in steel", "0.03 mm"]), (0.1e-3, 9.6, ["sheet of paper", "0.1 mm"]), (1e-2, 11.75, ["fingernail", "1 cm"]))
    DOWN = ((0.287e-9, 0.95, ["cell of iron", "0.287 nm"]), (1e-9, 3.1, ["sugar molecule", "1 nm"]), (0.65e-6, 5.3, ["red light", "0.65 µm"]),
            (70e-6, 7.6, ["hair", "0.07 mm"]), (0.3e-3, 9.65, ["grain of salt", "0.3 mm"]), (0.1, 12.2, ["spoon", "10 cm"]))
    for rowof, y, turn in ((UP, 5.35, 1), (DOWN, 1.35, -1)):
        for m, x, w in rowof:
            words(c, x, y, w)
            c.path([(x, y - turn * 0.45), (at(m), 3.3 + turn * (0.75 if turn > 0 else 0.62)), (at(m), 3.3)], color=GREY, width=0.8, layer=BACK)
            c.circle((at(m), 3.3), 0.075, fill=METAL, color=METAL, layer=MARK)
    says(c, 13.35, 0.3, "drawn, lengths rounded")
