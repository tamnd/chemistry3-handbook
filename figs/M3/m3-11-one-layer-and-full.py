"""M3, Chapter 11, Section 11.4. A surface with thirty places: the first molecules all find one, the last ones hardly any."""

# names
from _m3 import CERAMIC, mark, page, plot, line, says, words
from _m3_11 import SENT, used

from chb.figlib import FULL, figure
# end

H = 2.5


@figure("m3-11-one-layer-and-full", size=(FULL, H), kind="particles",
        alt="Left, three rows of the same surface with thirty places after 15, 60 and 150 molecules were sent. Right, a graph: the used places climb and come to a stop at 30, while a pile in which each molecule stays would go on in a straight line.")
def draw(c):
    page(c, FULL, H)
    for k, n in enumerate((15, 60, 150)):
        y0 = 4.3 - 1.55 * k
        full = used(n)
        for i in range(30):
            x, y = 0.45 + 0.4 * (i % 15), y0 + (0.0 if i < 15 else 0.52)
            c.circle((x, y), 0.15, fill="#EAC899" if i in full else "#FFFFFF", color="#8A5A2B" if i in full else "#94A3B8", width=1.0)
        words(c, 3.25, y0 + 0.95, f"{n} sent, {len(full)} places used")
    at = plot(c, (8.1, 1.45, 12.9, 5.4), (0, 150), (0, 40), (0, 50, 100, 150), (0, 10, 20, 30, 40), "molecules that were sent", "molecules that stayed", grid=True)
    line(c, at, [(0, 0), (40, 40)], colour="#64748B", dash="dashed", width=1.4)
    line(c, at, [(n, len(used(n))) for n in range(len(SENT) + 1)], colour=CERAMIC, width=1.8)
    for n in (15, 60, 150):
        mark(c, *at(n, len(used(n))))
    words(c, at(44, 36)[0], at(44, 36)[1], "if all stayed", pos="right", colour="#64748B")
    says(c, 13.35, 0.3, "simulated, each molecule tries one place")
