"""M3, Chapter 2, Section 2.1. Twelve lengths on a line of powers of ten."""

# names
import math

from _m3 import GREY, METAL, page, rect, says, words

from chb.figlib import BACK, FULL, MARK, figure, tint
# end

H = 2.65


@figure("m3-02-ladder-of-lengths", size=(FULL, H), kind="graph",
        alt="A line of lengths from 0.1 nm to 10 cm in steps of ten. Twelve things stand on it, from an atom of iron with 0.25 nm to a spoon with 10 cm. The part from 0.6 nm to about 1 mm is shaded as the home of the microstructure.")
def draw(c):
    page(c, FULL, H)
    def at(m):
        return 0.75 + 1.32 * (math.log10(m) + 10)

    LOW, HIGH = 2.93, 3.67
    for p, w in ((-10, "0.1 nm"), (-9, "1 nm"), (-8, "10 nm"), (-7, "0.1 µm"), (-6, "1 µm"), (-5, "10 µm"), (-4, "0.1 mm"), (-3, "1 mm"), (-2, "1 cm"), (-1, "10 cm")):
        x = at(10.0**p)
        words(c, x, 3.3, w)
        c.segment((x, LOW), (x, LOW + 0.13), width=1.0)
        c.segment((x, HIGH), (x, HIGH - 0.13), width=1.0)
    rect(c, 0.1, LOW, 13.25, HIGH, colour=METAL, width=1.2, fill=None)
    rect(c, at(0.6e-9), LOW, at(1e-3), HIGH, colour=None, width=0, fill=tint(METAL, 0.75), layer=BACK)
    UP = ((0.25e-9, 0.8, ["atom of iron", "0.25 nm"]), (0.6e-9, 2.95, ["border", "0.6 nm"]), (0.35e-6, 5.0, ["layer in pearlite", "0.35 µm"]),
          (30e-6, 7.45, ["grain in steel", "0.03 mm"]), (0.1e-3, 9.6, ["sheet of paper", "0.1 mm"]), (1e-2, 11.75, ["fingernail", "1 cm"]))
    DOWN = ((0.287e-9, 0.95, ["cell of iron", "0.287 nm"]), (1e-9, 3.1, ["sugar molecule", "1 nm"]), (0.65e-6, 5.3, ["red light", "0.65 µm"]),
            (70e-6, 7.6, ["hair", "0.07 mm"]), (0.3e-3, 9.65, ["grain of salt", "0.3 mm"]), (0.1, 12.2, ["spoon", "10 cm"]))
    for rowof, y, turn in ((UP, 5.35, 1), (DOWN, 1.35, -1)):
        for m, x, w in rowof:
            words(c, x, y, w)
            edge = HIGH if turn > 0 else LOW
            c.path([(x, y - turn * 0.45), (at(m), edge + turn * 0.4), (at(m), edge)], color=GREY, width=0.8, layer=BACK)
            c.circle((at(m), edge), 0.075, fill=METAL, color=METAL, layer=MARK)
    says(c, 13.35, 0.3, "drawn, lengths rounded")
