"""P6, Chapter 8, fig:qui-colours. The steps of solids as wavelengths of light, beside the light that crystals take up."""

from _p6_08 import C2, ENERGY, FACTOR, FULL, GREY, MANY, SMALL, STEP_OF, STORE, page, rect, scale, words

from chb.figlib import figure

LIGHT = (("NaCl", (51.2,), 1), ("KCl", (61.2,), 0), ("CaF$_2$", (24, 31.6), 1), ("CaCO$_3$", (6.7, 11.4, 29.4), 0))  # einstein1907, p. 189
TICKS = (0.3, 1, 3, 10, 30, 100, 300)


@figure("p6-08-colour-of-the-step", size=(FULL, 2.6), kind="graph",
        alt="A scale of wavelengths from 0.3 to 300 micrometres, with the light that we see from 0.4 to 0.7. Above: calcite at 6.7, 11.4 and "
        "29.4, fluorite at 24 and 31.6, rock salt at 51.2, potassium chloride at 61.2. Below: the steps of diamond at 11, silicon at 35, "
        "copper at 61 and lead at 287.")
def f(c):
    page(c, FULL, 2.6)
    y = 3.15
    at = scale(c, 0.8, 12.9, y, -0.5229, 2.5, TICKS)
    rect(c, at(0.4), y - 0.12, at(0.7), y + 0.12, color=MANY, fill=MANY, k=0.4, width=0.5)
    words(c, at(0.53), y + 0.4, "light we see", size=SMALL, color=MANY)
    words(c, 0.8, y - 0.85, "wavelength in µm", pos="right", size=SMALL, color=GREY)
    for name, waves, high in LIGHT:
        top = y + 1.2 + 0.75 * high
        for w in waves:
            c.segment((at(w), y + 0.08), (at(w), top), color=ENERGY, width=1.2)
            c.circle((at(w), top), 0.07, color=ENERGY, fill=ENERGY, width=0.4)
        mid = sum(at(w) for w in waves) / len(waves)
        if len(waves) > 1:
            c.segment((at(waves[0]), top), (at(waves[-1]), top), color=ENERGY, width=0.6)
        if name == "KCl":
            words(c, at(w) + 0.15, top, name, pos="right", color=ENERGY)
        else:
            words(c, at(8.7) if len(waves) > 2 else mid, top + 0.3, name, color=ENERGY)
    words(c, 0.8, 5.9, "light that crystals take up", pos="right", color=ENERGY)
    steps = (
        ("diamond", 1300, 0, FACTOR),
        ("silicon", STEP_OF["Si"], 0.75, STORE),
        ("copper", STEP_OF["Cu"], 0, STORE),
        ("lead", STEP_OF["Pb"], 0, STORE),
    )
    waves = [1e6 * C2 / t for _, t, _, _ in steps]
    assert [round(w) for w in waves] == [11, 35, 61, 287], waves
    for (name, t, down, _), w in zip(steps, waves):
        c.segment((at(w), y - 0.55), (at(w), y - 0.95 - down), color=FACTOR, width=1.2)
        c.segment((at(w), y - 0.1), (at(w), y - 0.2), color=FACTOR, width=1.2)
        words(c, at(w), y - 1.2 - down, name, color=FACTOR)
        words(c, at(w), y - 1.6 - down, f"{t:.0f} K", size=SMALL, color=FACTOR)
    words(c, 0.8, 0.5, "steps that fit the heat", pos="right", color=FACTOR)
