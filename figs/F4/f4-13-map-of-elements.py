"""F4, Chapter 13, fig:wor-map. Places on a world map that gave an element its name. The land is data/F4/land-outline."""

from _f4_world import COUNT, HUE, STRUT, land, page

from chb.figlib import FULL, figure

INK = HUE["place"]
# symbols, longitude and latitude of the place in degrees, and where the words stand from the mark, in centimetres
WORLD = (("Lv Bk Cf", -121, 37.5, (-0.95, -0.55)), ("Ts", -86, 36, (0.35, -0.6)), ("Nh", 138.5, 36.5, (0.75, 0.3)))
EUROPE = (("Y Tb Er Yb", 18.4, 59.4, (1.35, 0.25)), ("Ho", 18.1, 59.3, (0.6, -0.3)), ("Sc", 15, 65.5, (-0.7, 0.1)), ("Hf", 12.6, 55.7, (0.55, 0.1)),
          ("Sr", -5.6, 56.7, (-0.6, 0.15)), ("Lu", 2.4, 48.9, (-0.6, 0.15)), ("Ga Fr", 2, 46, (-0.65, -0.35)), ("Re", 6.2, 51.8, (-0.45, 0.4)),
          ("Hs", 9, 50.6, (0.55, -0.02)), ("Ds", 8.7, 49.9, (0.3, -0.5)), ("Ge", 11, 52.6, (0.62, 0.05)), ("Po", 20, 52, (0.55, 0)),
          ("Mg Mn", 22.8, 39.4, (0.95, 0.15)), ("Ru", 31, 50, (0.5, -0.1)), ("Mc", 37.6, 55.7, (0.5, -0.15)), ("Db", 37.2, 56.7, (0.5, 0.3)))


def marks(c, at, rows):
    for s, lon, lat, (dx, dy) in rows:
        p = at(lon, lat)
        c.segment(p, (p[0] + dx, p[1] + dy), color=INK, width=0.6)
        c.circle(p, 0.07, fill=INK, color="white", width=0.4)
        c.text((p[0] + dx, p[1] + dy), STRUT + s, pos="right" if dx > 0 else "left", gap=1, color=INK)


@figure("f4-13-map-of-elements", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="A map of the world above a larger map of Europe. In North America: livermorium, berkelium and californium in California, and "
            "tennessine. In Asia: nihonium in Japan. In Europe: Ytterby with four elements, France with two, Magnesia in Greece with "
            "two, and one each for Stockholm, Scandinavia, Copenhagen, Strontian, Paris, the Rhine, Hesse, Darmstadt, Germany, Poland, "
            "Ruthenia, Moscow and Dubna. No mark stands in Africa, South America or Australia.")
def map_of_elements(c):
    page(c, FULL, 3.55)
    window = (-14, 46, 36, 69)
    at, h = land(c, 0.1, 0.1, 8.0, window, 1.2)
    marks(c, at, EUROPE)
    at, high = land(c, 0.1, h + 0.2, 8.0)
    marks(c, at, WORLD)
    p, q = at(window[0], window[2]), at(window[1], window[3])
    c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=COUNT, width=1.0)
