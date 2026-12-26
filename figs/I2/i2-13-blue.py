"""I2, Chapter 13, Section 2: Prussian blue. fig:wrk-diesbach, fig:wrk-two-irons, fig:wrk-goes-over, fig:wrk-white.
The colours of the pots and of the solids are drawn, not measured."""

import math

from _i2 import STRUT, cross, page, shelves
from _i2_05 import glass
from _i2_13 import PHOTON
from _i2_13_draw import EDGE, IRON2, IRON3, SHORE, arrow, curl, disc, panel, person, wave

from chb.figlib import FULL, figure, tint

COLOURS = "real"
BLUE, RED, STONE = "#1B2F6B", "#A21C4B", "#2F5FA8"
CARBON, NITROGEN, WATER = "#334155", "#1D4ED8", "#0E7490"


def pot(c, x, y, hue, w=1.5, h=0.95):
    """A pot of paint: a bowl with a rim. (x, y) is the middle of its foot."""
    pts = [(x + w / 2 * math.cos(t), y + h + h * math.sin(t)) for t in (math.pi + math.pi * k / 30 for k in range(31))]
    c.polygon(pts, fill="#D6CFC4", color=EDGE, width=1.2)
    ring = [(x + w / 2 * math.cos(t), y + h + 0.16 * math.sin(t)) for t in (2 * math.pi * k / 40 for k in range(40))]
    c.polygon(ring, fill=hue, color=EDGE, width=1.2)


@figure("i2-13-story-of-a-blue", size=(FULL, 2.75), aspect="auto", kind="story",
        alt="Four frames. A man at a pot of purple-red paint. His jar is empty, and he stands before a second man who holds out a full one. The pot is dark blue, and "
            "he lifts both arms. A page with the year 1724 and a question mark where the name of the writer should be.")
def story(c):
    page(c, FULL, 2.75)
    words = (("Berlin, about 1706:", "red is wanted"), ("the potash is used up:", "take some of Dippel's"), ("the pot is blue,", "and nobody knows why"),
             ("London, 1724: a text,", "and no name on it"))
    for k, (one, two) in enumerate(words):
        x = 0.1 + 3.35 * k
        c.rounded_rect(x, 1.35, x + 3.2, 6.6, 0.12, fill="#FBF8F1", color=SHORE, width=0.9)
        c.segment((x + 0.05, 2.1), (x + 3.15, 2.1), color="#B8A88A", width=1.4)
        c.text((x + 1.6, 0.85), STRUT + one, gap=0)
        c.text((x + 1.6, 0.4), STRUT + two, gap=0)
        c.text((x + 0.32, 6.25), STRUT + rf"\textbf{{{k + 1}}}", gap=0)
    person(c, 0.95, 2.1, 3.0, "#475569", arm=(1.85, 3.4))
    pot(c, 2.35, 2.1, RED)
    c.segment((1.85, 3.4), (2.3, 3.15), color=EDGE, width=1.6)
    person(c, 4.2, 2.1, 3.0, "#475569", arm=(4.85, 3.7))
    person(c, 6.0, 2.1, 3.0, "#92400E", arm=(5.3, 4.1))
    glass(c, 5.18, 4.15, "#E7E2D6", w=0.55, h=0.7, full=0.8)
    person(c, 7.75, 2.1, 3.0, "#475569", arm=(8.45, 4.75))
    c.segment((7.45, 3.95), (7.05, 4.75), color="#475569", width=3.0)
    c.circle((7.05, 4.75), 0.13, fill=tint("#475569", 0.7), color="#475569", width=1.0)
    pot(c, 9.05, 2.1, BLUE)
    c.text((9.1, 5.6), STRUT + r"\textbf{!}", gap=0, size="large")
    c.polygon([(10.75, 2.6), (12.75, 2.6), (12.75, 5.7), (10.75, 5.7)], fill="white", color=EDGE, width=1.1)
    c.text((11.75, 5.35), STRUT + r"\textbf{1724}", gap=0)
    for j in range(5):
        c.segment((11.0, 4.9 - 0.32 * j), (12.5 - (0.6 if j == 4 else 0), 4.9 - 0.32 * j), color="mutedtext", width=1.1)
    c.rounded_rect(11.0, 2.8, 12.5, 3.3, 0.03, color="#BE123C", width=1.1)
    c.text((11.75, 3.05), STRUT + r"\textbf{?}", gap=0, color="#BE123C")


def iron(c, o, word, hue, ends, r=1.05, skip=()):
    """An iron with six neighbours, four in the page and two in front and behind. ends is a list of six words: right, up, left, down, front, back."""
    places = ((r, 0), (0, r), (-r, 0), (0, -r), (-0.55 * r, -0.62 * r), (0.55 * r, 0.62 * r))
    for k in (5, 1, 3, 0, 2, 4):
        if k in skip:
            continue
        p = (o[0] + places[k][0], o[1] + places[k][1])
        tone = {"C": CARBON, "N": NITROGEN, "O": WATER}[ends[k]]
        c.segment(o, p, color="ink" if k != 5 else "mutedtext", width=1.6 if k != 5 else 1.0)
        disc(c, p, ends[k] if ends[k] != "O" else "H_2O", 0.24 if ends[k] != "O" else 0.33, fill=tint(tone, 0.75), hue=tone, size="scriptsize")
        if k == 5:
            disc(c, o, word, 0.4, fill=tint(hue, 0.7), hue=hue)
    disc(c, o, word, 0.4, fill=tint(hue, 0.7), hue=hue)


@figure("i2-13-two-irons-two-charges", size=(FULL, 3.0), aspect="auto", kind="structure",
        alt="Left an iron 2 plus with six carbon atoms, right an iron 3 plus with five nitrogen atoms and one water. A cyanide joins them: 192 pm to carbon, "
            "204 pm to nitrogen. Below, boxes: six electrons in three pairs on the left, five single electrons on the right.")
def two(c):
    page(c, FULL, 3.0)
    a, b = (3.2, 5.5), (10.2, 5.5)
    c.segment((4.47, 5.57), (8.93, 5.57), color="ink", width=1.1)
    c.segment((4.47, 5.5), (8.93, 5.5), color="ink", width=1.1)
    c.segment((4.47, 5.43), (8.93, 5.43), color="ink", width=1.1)
    iron(c, a, "Fe^{2+}", IRON2, "CCCCCC", 1.25)
    iron(c, b, "Fe^{3+}", IRON3, "NNNONN", 1.25)
    c.label((4.15, 6.0), r"192\ \mathrm{pm}", pos="right", gap=0, halo=False)
    c.label((9.55, 6.0), r"204\ \mathrm{pm}", pos="left", gap=0, halo=False)
    c.text((6.7, 5.0), STRUT + "cyanide", gap=0, color="mutedtext")
    shelves(c, a[0], 1.35, 1.65, 6, "low")
    shelves(c, b[0], 1.35, 0.85, 5, "high")
    c.text((a[0], 0.6), STRUT + "large gap, no single electron", gap=0, color=IRON2)
    c.text((b[0], 0.6), STRUT + "small gap, five single electrons", gap=0, color=IRON3)


@figure("i2-13-electron-goes-over", size=(FULL, 2.85), aspect="auto", kind="orbital",
        alt="Shelves of two irons side by side. On the left iron 2 plus with three pairs on the lower shelf. An arrow of 171 kJ/mol goes up from there to the "
            "height of the lower shelf of the right iron, 3 plus with five single electrons. Below, the way of 508 pm over a cyanide.")
def over(c):
    page(c, FULL, 2.85)
    height = PHOTON / 700
    assert round(height) == 171
    scale = 2.0 / height
    low = 2.5
    shelves(c, 3.0, low, 3.15, 6, "low")
    top = low + scale * height
    shelves(c, 10.4, top, 0.95, 5, "high")
    c.segment((4.05, low), (6.55, low), color="mutedtext", width=0.8, dash="dashed")
    c.segment((6.2, top), (8.65, top), color="mutedtext", width=0.8, dash="dashed")
    c.arrow((6.38, low), (6.38, top), color=IRON3, width=2.0)
    c.label((6.55, low + 1.0), r"171\ \mathrm{kJ/mol}", pos="right", gap=0)
    wave(c, (4.4, 6.7), (6.2, 4.75), "#DC2626", n=5)
    c.text((4.75, 6.75), STRUT + "red light, 700 nm", pos="right", gap=0, color="#B91C1C")
    a, b = (3.0, 1.2), (10.4, 1.2)
    c.segment(a, b, color="ink", width=1.2)
    assert round(1016.6 / 2) == 508
    k = (b[0] - a[0]) / 508
    disc(c, (a[0] + 192 * k, 1.2), "C", 0.25, fill=tint(CARBON, 0.75), hue=CARBON, size="scriptsize")
    disc(c, (b[0] - 204 * k, 1.2), "N", 0.25, fill=tint(NITROGEN, 0.75), hue=NITROGEN, size="scriptsize")
    disc(c, a, "Fe^{2+}", 0.4, fill=tint(IRON2, 0.7), hue=IRON2)
    disc(c, b, "Fe^{3+}", 0.4, fill=tint(IRON3, 0.7), hue=IRON3)
    c.arrow((3.0, 0.4), (10.4, 0.4), color="ink", width=1.0)
    c.arrow((10.4, 0.4), (3.0, 0.4), color="ink", width=1.0)
    c.label((6.7, 0.4), r"508\ \mathrm{pm}", pos="center", gap=0, halo=True)


@figure("i2-13-white-when-all-are-two", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="Two nets of nine irons, joined by cyanides, each with a sample of the solid below. Left: every iron is marked 2 plus, and the sample is white. Right: "
            "the irons on the nitrogen side are marked 3 plus, and the sample is dark blue. An arrow with oxygen leads from left to right.")
def white(c):
    page(c, FULL, 2.75)
    s = 1.45
    for x0, right, name, hue in ((1.55, "2+", "white", "#FDFDFB"), (8.95, "3+", "blue", BLUE)):
        for i in range(3):
            for j in range(3):
                x, y = x0 + s * i, 3.1 + s * j
                for u, v in ((1, 0), (0, 1)):
                    if i + u < 3 and j + v < 3:
                        side = 1 if (i + j) % 2 == 0 else -1                          # carbon stands at the even irons
                        c.segment((x, y), (x + s * u, y + s * v), color="ink", width=1.0)
                        for f, t in ((0.5 - 0.11 * side, CARBON), (0.5 + 0.11 * side, NITROGEN)):
                            c.circle((x + s * f * u, y + s * f * v), 0.085, fill=t, color=t, width=0.6)
        for i in range(3):
            for j in range(3):
                even = (i + j) % 2 == 0
                q = "2+" if even else right
                tone = IRON2 if q == "2+" else IRON3
                disc(c, (x0 + s * i, 3.1 + s * j), q, 0.33, fill=tint(tone, 0.7), hue=tone)
        c.rounded_rect(x0, 1.1, x0 + 2 * s, 2.2, 0.12, fill=hue, color=EDGE, width=1.0)
        c.text((x0 + s, 0.6), STRUT + name, gap=0)
    arrow(c, 5.55, 7.85, 4.55, "air")
    for x, t, w in ((5.35, CARBON, "carbon end"), (5.35, NITROGEN, "nitrogen end")):
        y = 3.5 if t == CARBON else 3.0
        c.circle((x, y), 0.085, fill=t, color=t, width=0.6)
        c.text((x + 0.2, y), STRUT + w, pos="right", gap=0, color=t)
