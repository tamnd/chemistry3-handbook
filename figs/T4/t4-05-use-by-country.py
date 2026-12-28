"""T4, Chapter 5: the use of nitrogen in ten countries"""

from _t4_05 import BACK, data, dot, figure, FULL, GONE, GREY, page, RIGHT, says, tint, words

H = 3.1


@figure("t4-05-use-by-country", size=(FULL, H), kind="graph", aspect="auto",
        alt="Ten countries with two marks each. Denmark goes from 41 to 68 percent, France from 40 to 67, the United Kingdom from 30 to 56, the United States from 66 to 63, Brazil from 61 to 51, India from 42 to 33, Vietnam from 36 to 31, China from 67 to 30, Ethiopia from 60 to 84 and Nigeria from 123 to 85.")
def f(c):
    page(c, FULL, H)
    rows = data("T4", "people-and-nitrogen", "extract", "use-efficiency.csv")

    def mean(land, y0):
        got = [float(r["use_efficiency_percent"]) for r in rows if r["country"] == land and y0 <= int(r["year"]) < y0 + 5]
        assert len(got) == 5, (land, y0, len(got))
        return sum(got) / 5
    lands = ["Nigeria", "Ethiopia", "Denmark", "France", "United States", "United Kingdom", "Brazil", "India", "Vietnam", "China"]
    x0, x1, wide = 3.2, 12.9, 130
    for v in (0, 25, 50, 75, 100, 125):
        x = x0 + (x1 - x0) * v / wide
        c.segment((x, 1.35), (x, 7.0), color=GREY if v in (0, 100) else tint(GREY, 0.6), width=0.9 if v in (0, 100) else 0.6, layer=BACK)
        words(c, x, 1.05, str(v), colour="mutedtext")
    for k, land in enumerate(lands):
        y = 6.75 - 0.57 * k
        a, b = (x0 + (x1 - x0) * mean(land, t) / wide for t in (1961, 2010))
        ink = RIGHT if b > a else GONE
        words(c, 3.0, y, land, pos="left")
        if abs(b - a) > 0.7:
            c.segment((a, y), (b, y), color=ink, width=1.3)
        elif b != a:
            c.segment((a, y), (b, y), color=ink, width=1.3)
        c.circle((a, y), 0.12, color=ink, width=1.2, fill="#ffffff")
        c.circle((b, y), 0.12, color=ink, width=1.2, fill=ink)
    words(c, 13.4, 7.4, "ring 1961 to 1965, dot 2010 to 2014", pos="left", colour="mutedtext")
    words(c, 0.3, 7.4, "use of nitrogen, percent", pos="right", colour="mutedtext")
    says(c, 13.4, 0.45, "measured and collected, means of five years")
