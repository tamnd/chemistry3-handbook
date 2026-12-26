"""P5, Chapter 7, fig:ram-opening. The light of a lamp, and the light at the side of a tube with nitrogen, as a plate."""

from _p5 import STRUT, page, says
from _p5_07 import N2, VIOLET, Axis, comes_out

from chb.figlib import figure

NEW = comes_out(VIOLET, N2)


@figure("p5-07-opening-plate-of-1929", size=(5.3, 2.1), kind="graph",
        alt="Two grey strips above a scale from 395 to 460 nanometres. The upper strip, the light of the lamp, has one thick black line at 404.66. The lower strip, the light at the side of the nitrogen, has the same line and one faint thin line at 446.8.")
def plate(c):
    page(c, 5.3, 2.1)
    a = Axis(c, 3.2, 13.0, 395, 460, 1.35)
    for y, words in ((3.75, ("the lamp",)), (2.0, ("at the side of", "the nitrogen"))):
        c.polygon([(3.2, y), (13.0, y), (13.0, y + 1.2), (3.2, y + 1.2)], fill="#DDDFE2", color="light", width=0.6)
        for k, w in enumerate(words):
            c.text((3.05, y + 0.6 + 0.21 * (len(words) - 1) - 0.42 * k), STRUT + w, pos="left", gap=0)
        x = a(VIOLET)
        c.polygon([(x - 0.13, y), (x + 0.13, y), (x + 0.13, y + 1.2), (x - 0.13, y + 1.2)], fill="#15181C", color=None)
    c.segment((a(NEW), 2.0), (a(NEW), 3.2), color="#7C8088", width=1.5)
    c.text((a(NEW), 3.24), STRUT + "446.8", pos="above", size="small", gap=0)
    c.text((a(VIOLET), 4.97), STRUT + "404.7", pos="above", size="small", gap=0)
    a.draw((400, 410, 420, 430, 440, 450, 460), "wavelength in nm")
    says(c, 3.05, 0.45, "drawn from measured")
    c.text((3.05, 0.08), STRUT + "numbers", pos="left", color="mutedtext", gap=0)
