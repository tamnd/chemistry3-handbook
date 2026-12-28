"""M3, Chapter 6, fig:jnc-green. Photons out for 100 electrons in for lamps of indium gallium nitride, from the values collected in gorczyca2026."""

from _m3_06 import ATOM, FULL, MARK, RED, figure, page, pl, say, visible

COLOURS = "real"
LAMPS = [(450, 75.5), (471, 84.3), (415, 80), (435, 91.9), (385, 49.8), (395, 60), (527, 53.3), (525, 42), (526, 55.6), (525, 50), (530, 78.8), (617, 5.11),
         (600, 6.5), (612, 6.0), (620, 0.6), (652, 5.2), (629, 7.4), (625, 10.5), (672, 9.1), (682, 9.2)]
# Micro-LEDs, nano-LEDs and nanowires of the same two tables.
SMALL = [(450, 42), (440, 20.2), (518, 14), (530, 11.0), (515, 25.2), (500, 16.5), (617, 4.9), (600, 7.1), (620, 2.2), (630, 8.3)]
assert len(LAMPS) == 20 and len(SMALL) == 10 and max(e for nm, e in LAMPS + SMALL if nm >= 600) == 10.5


@figure("m3-06-green-is-hard", size=(FULL, 3.2), kind="graph",
        alt="Photons for 100 electrons against the wavelength from 370 to 700 nanometres. Between 415 and 471 the dots lie from 75 to 92. Around 527 they lie from 42 to 79. Rings for tiny lamps lie "
            "lower: 20 and 42 in the blue, 11 to 25 in the green. Beyond 600 all lie between 1 and 11.")
def green(c):
    page(c, FULL, 3.2)
    f = pl.Frame(c, (370, 700), (0, 100), box=(1.5, 1.5, 12.5, 7.1))
    f.axes(x="", y="", xticks=[400, 450, 500, 550, 600, 650, 700], yticks=[0, 20, 40, 60, 80, 100])
    for nm, e in LAMPS:
        c.circle(f(nm, e), 0.13, color=ATOM, width=0.7, fill=RED if nm > 610 else visible(nm), layer=MARK)
    for nm, e in SMALL:
        c.circle(f(nm, e), 0.12, color=RED if nm > 610 else visible(nm), width=1.5, fill="white", layer=MARK)
    say(c, f(442, 0)[0], f(0, 92)[1], "92, blue", pos="right")
    say(c, f(537, 0)[0], f(0, 79)[1], "79, green", pos="right")
    say(c, f(632, 0)[0], f(0, 17)[1], "10, red", pos="center")
    say(c, 7.0, 0.45, "wavelength / nm")
    say(c, 0.3, 7.65, "photons for 100 electrons", pos="right")
