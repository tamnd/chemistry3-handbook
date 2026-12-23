"""A2, Chapter 4, fig:frg-which-side. The bond of bromoethane to bromine breaks: one electron, two ways, two ions."""

from _a2_04 import FULL, GREY, ION, MASS, Sheet, dot, figure, half, page, plus, record, tex, words

PEAKS = {round(m): h for m, h in record("BROMOETHANE", 3)}


def arrival(c, y, near):
    """The measured bars of the two ions in a small box, with the ones of this way in colour."""
    s = Sheet(c, (10.0, 13.1, y - 0.85, y + 0.95), 20, 90, "", (29,), "", MASS)
    c.tick((s.x(80), y - 0.85), (0, 1), length=5)
    c.text((s.x(80), y - 0.85), "79, 81", pos="below", size="footnotesize", gap=3.4, tick=True)
    for at in (29, 79, 81):
        s.bar(at, PEAKS[at] / 100, colour=MASS if at in near else GREY, width=2.2)
    at = near[0] if len(near) == 1 else 80
    s.name(at, max(PEAKS[k] for k in near) / 100, "72" if at == 29 else "10 each")


@figure("a2-04-which-side-keeps-the-charge", size=(FULL, 2.9), aspect="auto", kind="mechanism",
        alt="The ion of bromoethane has one electron left in its bond to bromine. In the upper row a half arrow takes this electron to "
            "bromine: an ethyl cation, seen at 29 with the height 72, and a bromine atom with a single electron, not seen. In the lower row "
            "the electron goes to carbon: an ethyl radical, not seen, and a bromine cation, seen at 79 and 81 with the height 10 each.")
def sides(c):
    page(c, FULL, 2.9)
    for y, to_br in ((5.3, True), (1.75, False)):
        words(c, 0.95, y, tex("CH3CH2"))
        words(c, 3.05, y, "Br")
        c.segment((1.72, y), (2.18, y), color="ink", width=0.9)
        c.segment((2.42, y), (2.82, y), color="ink", width=0.9)
        dot(c, 2.3, y)
        plus(c, 2.3, y + 0.8, 0.17)
        half(c, (2.3, y + 0.12), (3.02, y + 0.22) if to_br else (1.45, y + 0.24), bend=0.5 if to_br else -0.5)
        c.arrow((3.75, y), (4.65, y), color=GREY, width=1.1)
        a, b = (ION, "mutedtext") if to_br else ("mutedtext", ION)
        words(c, 5.6, y, tex("CH3CH2"), colour=a)
        words(c, 6.95, y, "+")
        words(c, 7.8, y, "Br", colour=b)
        if to_br:
            plus(c, 6.4, y + 0.32, 0.15, ION)
            dot(c, 8.1, y)
        else:
            dot(c, 6.43, y)
            plus(c, 8.15, y + 0.32, 0.15, ION)
        words(c, 5.6, y - 0.6, "seen" if to_br else "not seen", colour=a)
        words(c, 7.8, y - 0.6, "not seen" if to_br else "seen", colour=b)
        arrival(c, y, (29,) if to_br else (79, 81))
        c.arrow((8.75, y), (9.65, y), color=GREY, width=1.1)
    c.segment((0.2, 3.55), (13.2, 3.55), color="light", width=0.6)
    words(c, 11.55, 7.0, "height, measured")
    words(c, 2.6, 7.0, "the last electron of the bond")
    words(c, 11.55, 0.17, "$m/z$ of the ion")
