"""M3, Chapter 6, fig:jnc-timeline. A century of light from crystals, 1907 to 2014, on a scale of years."""

from _m3_06 import FULL, GLOW, MARK, RED, figure, page, pl, say, visible

COLOURS = "real"
EVENTS = [(1907, "1907", ("a crystal", "glows"), GLOW, 1), (1925, "1920s", ("Losev", "studies it"), GLOW, -1), (1951, "1951", ("carriers", "explain it"), "#E5E7EB", 1),
          (1962, "1962", ("infrared,", "then red"), RED, -1), (1969, "late 1960s", ("red and green", "for sale"), visible(560), 1),
          (1986, "1986", ("good gallium", "nitride"), "#E5E7EB", -1), (1994, "1994", ("bright", "blue"), visible(450), 1), (2014, "2014", ("Nobel Prize", "for blue"), visible(450), -1)]


@figure("m3-06-from-red-to-white", size=(FULL, 2.7), kind="structure",
        alt="A line of years from 1900 to 2020 with eight marks. 1907 a crystal glows, 1920s Losev studies it, 1951 carriers explain it, 1962 infrared and then red, late 1960s red and green "
            "for sale, 1986 good gallium nitride, 1994 bright blue, 2014 Nobel Prize for blue.")
def years(c):
    page(c, FULL, 2.7)
    f = pl.Frame(c, (1900, 2020), (0, 1), box=(0.6, 0, 12.6, 1))
    y = 3.4
    c.path([(0.4, y), (12.95, y)], color="ink", width=1.2, arrow="->")
    for t in range(1900, 2011, 10):
        x = f(t, 0)[0]
        c.segment((x, y - 0.08), (x, y + 0.08), color="ink", width=0.8)
    for t, year, words, ink, way in EVENTS:
        x = f(t, 0)[0]
        c.segment((x, y), (x, y + 0.85 * way), color="muted", width=0.8)
        c.circle((x, y), 0.16, color="ink", width=0.8, fill=ink, layer=MARK)
        top = y + 2.1 if way > 0 else y - 1.2
        say(c, x, top, year, *words)
