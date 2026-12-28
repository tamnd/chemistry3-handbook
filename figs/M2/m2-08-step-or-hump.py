"""M2, Chapter 8, fig:mse-step-hill. The step of a gap beside the measured bites of the chromium ions in a ruby."""

from _m2_08 import FULL, GAP, WAVES, edge, figure, page, passes, pl, rainbow, say, table

RUBY = [(float(r["wavelength_nm"]), 10 ** -(float(r["absorbance"]) - 0.233)) for r in table("I2/chromium-stones", "spectra.csv") if r["stone"] == "ruby"]
SEEN = [(w, v) for w, v in RUBY if 400 <= w <= 700]
assert max(v for w, v in SEEN if 470 < w < 500) > 0.7
assert min(v for w, v in SEEN if 540 < w < 580) < 0.05


@figure("m2-08-step-or-hump", size=(FULL, 2.4), kind="spectrum",
        alt="Two curves of the share of the light that passes against the wavelength from 400 to 700 nanometres. Left, cadmium sulfide: zero up to about 500 and then a steep step to "
            "one. Right, ruby: low in the violet, a narrow peak of about seven tenths at 480, almost nothing from 530 to 590, and then a rise to nearly one in the red.")
def two(c):
    page(c, FULL, 2.4)
    say(c, 0.4, 5.75, "share that passes", pos="right")
    for x0, words, curve in ((0.9, "a step: a gap", list(zip(WAVES, passes(edge(GAP["CdS"])), strict=True))), (7.4, "two bites: an ion", SEEN)):
        f = pl.Frame(c, (400, 700), (0, 1.15), box=(x0, 1.75, x0 + 5.5, 4.8))
        f.axes(x="", y="", xticks=[], yticks=[0, 1])
        c.path([f(w, v) for w, v in curve if 400 <= w <= 700], color="ink", width=1.8)
        rainbow(c, f, 1.1, 1.6)
        say(c, x0 + 2.75, 5.2, words)
        for w in (400, 500, 600, 700):
            say(c, f(w, 0)[0], 0.8, str(w))
        say(c, x0 + 2.75, 0.3, "wavelength in nm")
