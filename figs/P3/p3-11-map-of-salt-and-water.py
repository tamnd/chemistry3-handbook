"""P3, Chapter 11, fig:osm-map. The map of salt and water from -30 to 10 degrees."""

from _p3_11 import HYDRATE, page, salt_map, words

from chb.figlib import FULL, figure


@figure("p3-11-map-of-salt-and-water", size=(FULL, 3.6), aspect="auto", kind="phase-map",
        alt="Map with percent of salt from 0 to 30 across and temperature from minus 30 to 10 degrees upward. The curve of ice falls from 0 degrees to the lowest point at 23.3 percent and minus 21.1 degrees. The curve of the salt rises almost upright from there. The fields are brine, ice and brine, hydrate and brine, salt and brine, and at the bottom ice and hydrate, both solid.")
def salt(c):
    page(c, FULL, 3.6)
    f = salt_map(c, (1.3, 1.3, 12.6, 8.2))
    words(c, *f(28.1, -9.4), "brine", HYDRATE)
    words(c, *f(28.1, -12.2), "and", HYDRATE)
    words(c, *f(28.1, -15.0), "hydrate", HYDRATE)
    words(c, *f(28.3, 6.6), "brine", "mutedtext")
    words(c, *f(28.3, 3.6), "and salt", "mutedtext")
    words(c, *f(22.4, -23.4), "−21.1 °C, 23.3 percent", "ink", pos="left", size="footnotesize")
