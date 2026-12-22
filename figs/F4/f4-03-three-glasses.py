"""F4, Chapter 3, fig:sal-three-glasses. Three ideas of barium bromide in water. The places are set by hand."""

from _f4_tags import page

from chb.figlib import FULL, figure
from chb.figlib import elements as el

R = {"Ba": 0.3, "Br": 0.26}
GLASSES = (
    ("A", "three molecules", [((0.9, 2.3), ((-0.52, 0), (0.52, 0))), ((2.5, 1.65), ((-0.4, 0.36), (0.4, -0.36))),
                              ((1.1, 0.8), ((-0.4, -0.3), (0.42, 0.3)))], 0),
    ("B", "bromine in pairs", [((0.6, 2.3), ((1.0, -0.05), (1.5, 0.1))), ((2.95, 1.55), ((-2.45, -0.1), (-1.95, 0.05))),
                               ((0.6, 0.55), ((1.4, 0.0), (1.9, 0.15)))], 2),
    ("C", "each ion alone", [((0.75, 2.3), ((0.85, 0.05), (0.0, -0.8))), ((2.6, 1.55), ((0.1, 0.9), (0.3, -0.85))),
                             ((1.55, 0.7), ((-1.0, -0.1), (0.05, 0.85)))], 2),
)


@figure("f4-03-three-glasses", size=(FULL, 1.95), aspect="auto", kind="particles",
        alt="Three glasses with three barium and six bromine atoms each. In glass A each barium has two bromines fixed to it. "
            "In glass B there are three barium ions with two plus charges, and the bromines swim in touching pairs. In "
            "glass C there are three barium ions and six single bromide ions with one minus charge each.")
def three_glasses(c):
    page(c, FULL, 1.95)
    for k, (letter, words, units, plus) in enumerate(GLASSES):
        x0, y0, w = 0.25 + 4.55 * k, 0.95, 3.8
        c.polygon([(x0, y0), (x0 + w, y0), (x0 + w, y0 + 3.0), (x0, y0 + 3.0)], fill="#E6F1F7", color=None, width=0)
        c.path([(x0, y0 + 3.6), (x0, y0), (x0 + w, y0), (x0 + w, y0 + 3.6)], color="ink", width=1.4)
        c.segment((x0, y0 + 3.0), (x0 + w, y0 + 3.0), color="muted", width=0.8)
        n = {"Ba": 0, "Br": 0}
        for (x, y), others in units:
            x, y = x0 + x + 0.2, y0 + y
            for dx, dy in others:
                if letter == "A":
                    c.segment((x, y), (x + dx, y + dy), color="ink", width=1.6)
            if letter == "B":
                (a, b), (d, e) = others
                c.segment((x + a, y + b), (x + d, y + e), color="ink", width=1.6)
            for dx, dy in others:
                assert x0 + 0.27 < x + dx < x0 + w - 0.27 and y0 + 0.27 < y + dy < y0 + 2.75
                el.atom(c, (x + dx, y + dy), "Br", r=R["Br"], charge=-1 if letter == "C" else 0)
                n["Br"] += 1
            el.atom(c, (x, y), "Ba", r=R["Ba"], charge=plus)
            n["Ba"] += 1
            if letter == "B":
                c.label((x + max(others[0][0], others[1][0]) + 0.42, y + 0.32), "2{-}", pos="center", size="footnotesize")
        assert n == {"Ba": 3, "Br": 6}
        c.text((x0 + w / 2, 0.35), rf"\strut \textbf{{{letter}}}: {words}")
