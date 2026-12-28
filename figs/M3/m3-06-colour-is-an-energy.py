"""M3, Chapter 6, fig:jnc-colour-energy. The strip of visible light with a scale of wavelength above and one of energy below."""

from _m3_06 import DIODES, FULL, HC, MARK, ev, figure, page, pl, rainbow, say

COLOURS = "real"
assert [round(ev(nm), 2) for _, nm, _ in DIODES] == [1.99, 2.12, 2.19, 2.65]


@figure("m3-06-colour-is-an-energy", size=(FULL, 2.15), kind="spectrum",
        alt="A strip of light from violet at 400 nanometres to red at 700. Above it the wavelength has equal steps. Below it the marks for 3.0, 2.75, 2.5, 2.25, 2.0 and 1.8 "
            "electronvolts get further apart to the right. Four lines mark the diodes: blue at 467, green at 567, orange at 586 and red at 623 nanometres.")
def strip_of_light(c):
    page(c, FULL, 2.15)
    f = pl.Frame(c, (390, 730), (0, 1), box=(0.7, 2.3, 12.8, 3.5))
    rainbow(c, f, 2.3, 3.5, 400, 700, 4)
    for nm in range(400, 701, 50):
        x = f(nm, 0)[0]
        c.segment((x, 3.5), (x, 3.65), color="ink", width=0.8)
        say(c, x, 3.95, str(nm))
    say(c, 12.95, 4.55, "wavelength / nm", pos="left")
    for e in (3.0, 2.75, 2.5, 2.25, 2.0, 1.8):
        x = f(HC / e, 0)[0]
        c.segment((x, 2.3), (x, 2.12), color="ink", width=0.8)
        say(c, x, 1.82, f"{e:g}" if e != 3.0 and e != 2.0 else f"{e:.1f}")
    say(c, 12.95, 1.2, "energy of one photon / eV", pos="left")
    for (name, nm, _), y, dx in zip(DIODES, (4.85, 5.35, 4.85, 4.85), (0.2, 0, -0.2, 0), strict=True):
        x = f(nm, 0)[0]
        c.segment((x, 2.3), (x, 3.5), color="white", width=1.8, layer=MARK)
        c.segment((x, 3.5), (x, y - 0.22 if dx == 0 else y - 0.25), color="ink", width=0.7, dash="dotted")
        say(c, x + dx, y, name)
