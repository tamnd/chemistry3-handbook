"""M3, Chapter 9, fig:lum-check-coldest. Three ways to make white light, as rows of colours on a scale of wavelengths."""

from _m3_09 import BACK, FILL, MARK, page, visible, words

from chb.figlib import FULL, figure

H = 2.6
COLOURS = "real"                                         # the powder of 560 nm looks yellow, for its light is a wide band
ROWS = (("a", (450,), ((450, 560),)), ("b", (405,), ((405, 450), (405, 530), (405, 620))), ("c", (450, 530, 620), ()))
assert round(100 * (1 - 450 / 560), 1) == 19.6 and round(100 * (1 - 405 / 620), 1) == 34.7


@figure("m3-09-check-coldest-white", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three lamps on a scale of wavelengths from 400 to 700 nanometres. a: a blue diode at 450, and an arrow to yellow at 560. b: a violet diode at 405, and arrows to blue at 450, green at 530 and red at 620. c: "
            "three diodes at 450, 530 and 620, without any arrow.")
def coldest(c):
    page(c, FULL, H)
    x0, x1 = 1.5, 12.4

    def at(nm):
        return x0 + (x1 - x0) * (nm - 395) / 255

    for nm in range(400, 651, 50):
        c.segment((at(nm), 1.15), (at(nm), 5.6), color="light", width=0.7, layer=BACK)
        words(c, at(nm), 0.85, str(nm))
    c.path([(x0, 1.15), (x1 + 0.4, 1.15)], color="ink", width=1.0, arrow="->")
    words(c, (x0 + x1) / 2, 0.35, "wavelength in nm", colour="mutedtext")
    for (name, diodes, turned), y in zip(ROWS, (4.75, 3.15, 1.6), strict=True):
        words(c, 0.9, y, rf"\textit{{{name}}}")
        for nm in diodes:
            c.polygon([(at(nm) - 0.17, y - 0.2), (at(nm) + 0.17, y - 0.2), (at(nm) + 0.17, y + 0.2), (at(nm) - 0.17, y + 0.2)], color="ink", width=1.0, fill=visible(nm), layer=MARK)
        for k, (a, b) in enumerate(turned):
            up = 0.42 + 0.27 * k
            c.path([(at(a), y + 0.24), (at(a) + 0.12 * (k + 1), y + up), (at(b) - 0.1, y + up), (at(b), y + 0.2)], color="muted", width=1.0, arrow="->", layer=FILL)
            c.circle((at(b), y), 0.19, color="ink", width=0.6, fill="#E3C800" if b == 560 else visible(b), layer=MARK)
    c.polygon([(2.6, 5.95), (2.94, 5.95), (2.94, 6.3), (2.6, 6.3)], color="ink", width=1.0, fill="#FFFFFF", layer=MARK)
    words(c, 3.1, 6.12, "a diode sends it", pos="right", gap=0)
    c.circle((7.2, 6.12), 0.19, color="ink", width=0.6, fill="#FFFFFF", layer=MARK)
    words(c, 7.55, 6.12, "a powder makes it", pos="right", gap=0)
