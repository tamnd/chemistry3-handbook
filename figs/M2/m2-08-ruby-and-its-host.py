"""M2, Chapter 8, fig:mse-ruby. A hundred places for metal ions: all aluminium, or one with chromium."""

from _m2_08 import FILL, FULL, MAIN, MARK, figure, look, np, page, say, stone, table

ROWS = [(float(r["wavelength_nm"]), 10 ** -(float(r["absorbance"]) - 0.233)) for r in table("I2/chromium-stones", "spectra.csv") if r["stone"] == "ruby"]


def ruby():
    from _m2_08 import WAVES

    w, v = np.array(sorted(ROWS)).T
    return look(np.clip(np.interp(WAVES, w, v), 0, 1))


@figure("m2-08-ruby-and-its-host", size=(FULL, 2.4), kind="particles",
        alt="Two squares, each with ten rows of ten small circles. In the left square all circles are grey, and beside it stands a colourless stone. In the right square one circle is "
            "red, and beside it stands a red stone.")
def pair(c):
    page(c, FULL, 2.4)
    red = ruby()
    for x0, ink, words in ((0.6, "#FFFFFF", "aluminium oxide"), (7.2, red, "with chromium: ruby")):
        for i in range(10):
            for j in range(10):
                one = ink != "#FFFFFF" and (i, j) == (6, 5)
                c.circle((x0 + 0.38 * i, 1.35 + 0.38 * j), 0.17 if one else 0.13, color="ink" if one else "muted", width=0.8 if one else 0.5,
                         fill=red if one else "#E5E7EB", layer=MARK if one else MAIN)
        stone(c, x0 + 4.75, 3.05, 1.7, ink)
        say(c, x0 + 1.7, 5.4, words)
    say(c, 6.7, 0.5, "100 places for metal ions, seen flat")
    assert FILL
