"""Q1, Chapter 5, fig:hat-deuterium-beside-hydrogen. The red line of both atoms on a stretched scale; places measured, widths drawn by hand."""

from _q1_05 import FILL, HEAVY, INK, LIGHT, MD, MOST, SEEN, page, text, wavelength

from chb.figlib import figure

COLOURS = "real"
H = 2.2
LEFT, RIGHT, LOW, HIGH = 2.2, 11.8, 656.05, 656.75
assert round(SEEN[3] - HEAVY[3], 3) == 0.181 and round(wavelength(3) - wavelength(3, mass=MD), 3) == 0.179


def at(nm):
    return LEFT + (RIGHT - LEFT) * (nm - LOW) / (HIGH - LOW)


@figure("q1-05-deuterium-beside-hydrogen", size=(MOST, H), kind="spectrum",
        alt="Two black strips over each other from 656.1 to 656.7 nanometres. In the upper one the red line of hydrogen is at 656.463, in the lower one the red line of deuterium is at 656.282. An arrow between them is marked 0.181 nanometres.")
def lines(c):
    page(c, MOST, H)
    for y, name, nm in ((3.75, "hydrogen", SEEN[3]), (2.05, "deuterium", HEAVY[3])):
        c.path([(LEFT, y), (RIGHT, y), (RIGHT, y + 0.95), (LEFT, y + 0.95)], closed=True, color=None, fill="#101010", layer=FILL)
        text(c, LEFT, y + 0.48, name, INK, "left", gap=5, size="small")
        for w, col in ((0.36, "#3B1010"), (0.24, "#7A1717"), (0.13, "#D82A2A"), (0.05, "#FF6A5A")):
            x = at(nm)
            c.path([(x - w, y), (x + w, y), (x + w, y + 0.95), (x - w, y + 0.95)], closed=True, color=None, fill=col, layer=FILL)
        text(c, at(nm), y + 1.18 if name == "hydrogen" else y - 0.25, f"{nm:.3f}", LIGHT[3], gap=0)
    a, b = at(HEAVY[3]), at(SEEN[3])
    c.arrow((b, 3.38), (a, 3.38), color=INK, width=1.0, both=True)
    c.segment((a, 3.05), (a, 3.6), color=INK, width=0.5)
    c.segment((b, 3.2), (b, 3.72), color=INK, width=0.5)
    text(c, b + 0.1, 3.38, "0.181 nm", INK, "right", gap=2)
    c.arrow((LEFT, 1.05), (RIGHT + 0.15, 1.05), color=INK, width=0.6)
    for k in range(7):
        t = 656.1 + 0.1 * k
        c.segment((at(t), 1.05), (at(t), 0.93), color=INK, width=0.6)
        text(c, at(t), 0.62, f"{t:.1f}", INK, gap=0)
    text(c, 1.75, 0.62, "nm", INK, "right", gap=0)
