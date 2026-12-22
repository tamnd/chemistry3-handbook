"""Shared by the figures of F4 Chapter 13: the origin of the names of the elements, the roots of the temporary names, the
stems of medicines, and the outline of the land. The sizes are in centimetres."""

import csv

from _f4_tags import COUNT, MARK, MINUS, PLUS, STRUT, page, tag, tint, word

from chb.figlib import elements as el

VIOLET = "#6D28D9"
# 118 names in five groups, after the list wikipediaelementnames2026. The sorting is ours.
ORIGIN = {
    "place": "Mg Sc Mn Ga Ge Sr Y Ru Eu Tb Ho Er Yb Lu Hf Re Po Fr Am Bk Cf Db Hs Ds Nh Mc Lv Ts",
    "person": "Sm Gd Cm Es Fm Md No Lr Rf Sg Bh Mt Rg Cn Fl Og",
    "god or sky": "He Ti V Se Nb Pd Te Ce Pm Tm Ta Hg Th U Np Pu",
    "property": "H N O Ne P Cl Ar Cr Br Kr Rb Mo Tc Rh In I Xe Cs Ba La Pr Nd Dy Os Ir Pt Tl At Ra Ac Pa",
    "old word": "Li Be B C F Na Al Si S K Ca Fe Co Ni Cu Zn As Zr Ag Cd Sn Sb W Au Pb Bi Rn",
}
ORIGIN = {k: v.split() for k, v in ORIGIN.items()}
assert sorted(sum(ORIGIN.values(), [])) == sorted(el.SYMBOLS)
assert [len(v) for v in ORIGIN.values()] == [28, 16, 16, 31, 27]
HUE = {"place": PLUS, "person": MINUS, "god or sky": VIOLET, "property": COUNT, "old word": "#475569"}


def pale(colour, t):
    """A colour mixed with white, as #RRGGBB: 0 is the colour, 1 is white."""
    n = [int(colour[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(v + (255 - v) * t):02X}" for v in n)


ROOTS = ("nil", "un", "bi", "tri", "quad", "pent", "hex", "sept", "oct", "enn")


def temporary(z):
    """The temporary name of element z and its symbol."""
    digits = [int(d) for d in str(z)]
    name = "".join(ROOTS[d] for d in digits) + "ium"
    name = name.replace("nnn", "nn").replace("ii", "i")
    return name, "".join(ROOTS[d][0] for d in digits).capitalize()


assert [temporary(z) for z in (113, 115, 117, 118, 119, 122, 123, 190)] == [
    ("ununtrium", "Uut"), ("ununpentium", "Uup"), ("ununseptium", "Uus"), ("ununoctium", "Uuo"), ("ununennium", "Uue"),
    ("unbibium", "Ubb"), ("unbitrium", "Ubt"), ("unennilium", "Uen")]
assert len({temporary(z)[0] for z in range(101, 1000)}) == len({temporary(z)[1] for z in range(101, 1000)}) == 899

# stem, what the family does, one medicine
STEMS = (("olol", "beta blocker, for the heart", "atenolol"), ("pril", "lowers the blood pressure", "captopril"),
         ("sartan", "lowers it in another way", "losartan"), ("vastatin", "lowers cholesterol", "simvastatin"),
         ("prazole", "less acid in the stomach", "omeprazole"), ("cillin", "antibiotic, against bacteria", "amoxicillin"),
         ("vir", "acts against a virus", "aciclovir"), ("caine", "makes one place numb", "procaine"))
assert all(m.endswith(s) for s, _, m in STEMS)


def _cut(ring, k, limit, sign):
    """The part of a closed ring on one side of a line: coordinate k is at most (sign 1) or at least (sign -1) the limit."""
    out = []
    for p, q in zip(ring, ring[1:] + ring[:1], strict=True):
        a, b = sign * (limit - p[k]), sign * (limit - q[k])
        if a >= 0:
            out.append(p)
        if (a > 0 > b) or (a < 0 < b):
            t = a / (a - b)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def land(c, x, y, w, window=(-180, 180, -56, 78), stretch=1.0, fill="#E7E5DF"):
    """The land inside a window (west, east, south, north) in degrees, in a frame w wide with its lower left corner at (x, y).
    One degree of latitude is `stretch` times as long as one degree of longitude. Gives (a function from (lon, lat) to the
    page, the height of the frame)."""
    west, east, south, north = window
    k = w / (east - west)
    h = k * stretch * (north - south)

    def at(lon, lat):
        return x + k * (lon - west), y + k * stretch * (lat - south)

    rings = {}
    with open("data/F4/land-outline/extract/land.csv", newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            rings.setdefault(r["ring"], []).append((float(r["lon"]), float(r["lat"])))
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, fill="#F1F7FB", color="muted", width=0.5)
    for ring in rings.values():
        ring = ring[:-1]
        for k_, limit, sign in ((0, west, -1), (0, east, 1), (1, south, -1), (1, north, 1)):
            ring = _cut(ring, k_, limit, sign) if ring else ring
        if len(ring) > 2:
            c.polygon([at(*p) for p in ring], fill=fill, color="muted", width=0.35)
    c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="muted", width=0.6)
    return at, h


def triangle(c, x, y, r, digit, letters="", colour=MARK):
    """The code of a plastic: a triangle with its middle at (x, y), a digit in it and letters below."""
    ends = [(x + r * u, y + r * v) for u, v in ((0, 1), (-0.866, -0.5), (0.866, -0.5))]
    c.polygon(ends, fill=tint(colour, 0.88), color=colour, width=2.0)
    c.text((x, y - 0.06 * r), STRUT + rf"\textbf{{{digit}}}", color=colour)
    if letters:
        c.text((x, y - 0.5 * r - 0.3), STRUT + letters, color=colour)


# the milestone: the one field that the reader gets in each of the 60 rows of data/F4/f4-names
GIVEN = {
    "name": (3, 6, 9, 12, 22, 24, 27, 30, 34, 36, 40, 47, 49, 50, 53),
    "formula": (2, 4, 5, 7, 8, 10, 11, 16, 17, 18, 23, 25, 28, 29, 33),
    "drawing": (14, 19, 21, 26, 32, 37, 39, 41, 42, 45, 51, 54, 55, 56, 59),
    "line": (1, 13, 15, 20, 31, 35, 38, 43, 44, 46, 48, 52, 57, 58, 60),
}
NO_LINE = (7, 11, 21, 22, 23, 24)                        # solids and complexes: the line is only read
assert sorted(sum(GIVEN.values(), ())) == list(range(1, 61)) and all(len(v) == 15 for v in GIVEN.values())
assert not set(NO_LINE) & set(GIVEN["line"])

CJK = r"{\fontspec{FandolSong-Regular.otf} %s}"          # Chinese and Japanese characters in a text of a figure

__all__ = ["CJK", "COUNT", "GIVEN", "HUE", "MARK", "MINUS", "NO_LINE", "ORIGIN", "PLUS", "ROOTS", "STEMS", "STRUT", "VIOLET", "land", "page", "pale", "tag", "temporary", "tint", "triangle", "word"]
