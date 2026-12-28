"""M2, Chapter 8, fig:mse-edge-step. White light and a crystal with a gap of 2.42 eV: what is stopped, what passes and the colour that is left."""

from _m2_08 import (
    ANTI,
    BOND,
    FULL,
    GAP,
    WAVES,
    card,
    edge,
    figure,
    look,
    page,
    passes,
    pl,
    rainbow,
    say,
)

NM = edge(GAP["CdS"])
assert round(NM) == 512


@figure("m2-08-edge-in-the-spectrum", size=(FULL, 2.7), kind="spectrum",
        alt="The share of the light that passes against the wavelength from 400 to 700 nanometres. It is zero up to about 500, rises in a steep step at 512 and stays at one. Under "
            "it a strip of all colours and a second strip in which violet, blue and the first green are missing. At the right a yellow square.")
def step(c):
    page(c, FULL, 2.7)
    f = pl.Frame(c, (400, 700), (0, 1.15), box=(1.5, 3.0, 9.6, 6.1))
    f.axes(x="", y="", xticks=[], yticks=[0, 1])
    t = passes(NM)
    c.path([f(w, v) for w, v in zip(WAVES, t, strict=True) if 400 <= w <= 700], color="ink", width=2.0)
    c.segment(f(NM, 0), f(NM, 1.15), color="muted", width=0.8, dash="dashed")
    say(c, f(452, 0)[0], 4.9, "stopped", color=ANTI)
    say(c, f(610, 0)[0], 5.0, "passes", color=BOND)
    say(c, 0.5, 6.5, "share that passes", pos="right")
    rainbow(c, f, 2.15, 2.75)
    rainbow(c, f, 1.25, 1.85)
    a, b = f(400, 0)[0], f(NM, 0)[0]
    c.polygon([(a, 1.23), (b, 1.23), (b, 1.87), (a, 1.87)], color=None, fill="#1F2937")
    say(c, 9.8, 2.45, "white light", pos="right")
    say(c, 9.8, 1.55, "what is left", pos="right")
    for w in (400, 512, 600, 700):
        say(c, f(w, 0)[0], 0.8, str(w))
    say(c, 5.5, 0.3, "wavelength in nm")
    card(c, 10.6, 3.6, 12.6, 5.6, color="ink", fill=look(t), r=0.08)
    say(c, 11.6, 3.2, "to the eye")
