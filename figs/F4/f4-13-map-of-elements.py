"""F4, Chapter 13, fig:wor-map. Places on a world map that gave an element its name. The land is data/F4/land-outline."""

from _f4_world import COUNT, HUE, STRUT, land, page

from chb.figlib import FULL, figure

INK = HUE["place"]
# symbols, the place, its longitude and latitude in degrees, and where the words stand from the mark, in centimetres
WORLD = (("Lv", "Livermore", -121, 37.5, None), ("Bk", "Berkeley", -121, 37.5, None), ("Cf", "California", -121, 37.5, None),
         ("Ts", "Tennessee", -86, 36, (0.3, -0.55)), ("Nh", "Japan", 138.5, 36.5, (0.1, -0.5)))
EUROPE = (("Sc", "Scandinavia", 15, 65.5, (-0.7, 0.1)), ("Y Tb Er Yb", "Ytterby", 18.4, 59.4, (0.9, 0.3)),
          ("Ho", "Stockholm", 18.1, 59.3, (0.65, -0.3)), ("Hf", "Copenhagen", 12.6, 55.7, (0.6, 0.1)), ("Sr", "Strontian", -5.6, 56.7, (-0.3, 0.45)),
          ("Lu", "Paris", 2.4, 48.9, (-0.6, 0.15)), ("Ga Fr", "France", 2, 46, (0.6, -0.4)), ("Re", "the Rhine", 6.2, 51.8, (-0.45, 0.45)),
          ("Hs", "Hesse", 9, 50.6, (0.6, 0.0)), ("Ds", "Darmstadt", 8.7, 49.9, (0.4, -0.5)), ("Ge", "Germany", 11, 52.6, (0.6, 0.12)),
          ("Po", "Poland", 20, 52, (0.55, 0)), ("Ru", "Ruthenia", 31, 50, (0.5, -0.1)), ("Mc", "Moscow", 37.6, 55.7, (0.45, -0.25)),
          ("Db", "Dubna", 37.2, 56.7, (0.4, 0.3)), ("Mg Mn", "Magnesia", 22.8, 39.4, (0.95, 0.35)))
COLUMNS = ((7.8, 0.62, WORLD + EUROPE[7:12]), (10.4, 0.62, EUROPE[:1] + EUROPE[2:6] + EUROPE[12:15]), )
WIDE = ((10.4, 1.05, (EUROPE[6], EUROPE[15])), (7.8, 1.75, (EUROPE[1],)))


def marks(c, at, rows):
    for s, _, lon, lat, d in rows:
        p = at(lon, lat)
        c.circle(p, 0.06, fill=INK, color="white", width=0.4)
        if d:
            c.segment(p, (p[0] + d[0], p[1] + d[1]), color=INK, width=0.6)
            c.text((p[0] + d[0], p[1] + d[1]), STRUT + s, pos="right" if d[0] > 0 else "left", gap=1, color=INK)


@figure("f4-13-map-of-elements", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="A map of Europe with sixteen marked places, a small map of the world and a list. In Europe: Ytterby with four elements, "
            "France with two, Magnesia in Greece with two, and one each for Stockholm, Scandinavia, Copenhagen, Strontian, Paris, the "
            "Rhine, Hesse, Darmstadt, Germany, Poland, Ruthenia, Moscow and Dubna. In North America: Livermore, Berkeley, California "
            "and Tennessee. In Asia: Japan. No mark stands in Africa, South America or Australia.")
def map_of_elements(c):
    page(c, FULL, 2.95)
    window = (-14, 46, 36, 69)
    at, high = land(c, 0.1, 0.1, 7.5, window, 1.76)
    marks(c, at, EUROPE)
    at, h = land(c, 7.8, 0.1 + high - 5.56 * 130 / 360, 5.56, (-180, 180, -56, 74))
    marks(c, at, WORLD)
    p = at(-121, 37.5)
    c.segment(p, (p[0] - 0.1, p[1] - 0.6), color=INK, width=0.6)
    c.text((p[0] - 0.15, p[1] - 0.8), STRUT + "Lv Bk Cf", pos="center", color=INK)
    p, q = at(window[0], window[2]), at(window[1], window[3])
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=COUNT, width=1.0)
    y = dict.fromkeys((7.8, 10.4), 0.1 + high - h - 0.35)
    for x, gap, rows in COLUMNS + WIDE:
        for s, place, *_ in rows:
            c.text((x, y[x]), STRUT + s, pos="right", gap=0, color=INK)
            c.text((x + gap, y[x]), STRUT + place, pos="right", gap=0)
            y[x] -= 0.44
