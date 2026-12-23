"""S15, Chapter 4, fig:kar-road-to-the-table. From the litres of 1809 to the table of 1869."""

from _s15 import GREY, MARK, STRUT, ideas, page

from chb.figlib import FULL, figure

W, H = 3.9, 1.45


@figure("s15-04-road-to-the-table", size=(FULL, 2.3), kind="map",
        alt="Six boxes with years in two rows, joined by arrows. 1809 Gay-Lussac: litres of gases. 1811 Avogadro: equal volumes, equal numbers. 1858 Cannizzaro: the course. 1860: copies of it at the meeting in Karlsruhe. 1864 Meyer: a book with Cannizzaro's views. 1869 Mendeleev: the table. "
            "The first three lead to each other, then to the meeting, and from the meeting one arrow goes to Meyer and one to Mendeleev.")
def road(c):
    page(c, FULL, 2.3)
    x, up, low = (2.05, 6.73, 11.41), 4.25, 1.55
    ideas(c, {"gay": (x[0], up, W, H, ["Gay-Lussac:", "litres of gases"]), "avo": (x[1], up, W, H, ["Avogadro: equal", "volumes, equal numbers"]), "can": (x[2], up, W, H, ["Cannizzaro:", "the course"], MARK),
              "kar": (x[2], low, W, H, ["Karlsruhe: he speaks,", "and his book goes round"]), "mey": (x[1], low, W, H, ["Meyer: a book with", "Cannizzaro's views"]), "men": (x[0], low, W, H, ["Mendeleev: the table", "of the elements"])},
          [("gay", "avo"), ("avo", "can"), ("can", "kar"), ("kar", "mey")])
    c.path([(x[2], low - H / 2), (x[2], 0.35), (x[0], 0.35), (x[0], low - H / 2 - 0.05)], color=MARK, width=0.9, arrow="->")
    for u, v, t in ((x[0], up, "1809"), (x[1], up, "1811"), (x[2], up, "1858"), (x[2], low, "1860"), (x[1], low, "1864"), (x[0], low, "1869")):
        c.text((u + (0.75 if t == "1860" else 0), v + H / 2 + 0.24), STRUT + t, color=MARK if t == "1858" else GREY)
