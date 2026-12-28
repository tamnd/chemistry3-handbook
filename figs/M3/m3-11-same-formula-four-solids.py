"""M3, Chapter 11, Section 11.1. Four cuts at one scale through four solids with one formula."""

# names
from _m3 import page, rect, says, words
from _m3_11 import SOLID, bar, crowd, oval, warm
from _micro import BORDER, cells, grains, starts

from chb.figlib import FULL, MARK, figure
# end

H = 2.5


@figure("m3-11-same-formula-four-solids", size=(FULL, H), kind="drawing",
        alt="Four square cuts. The cup shows grains with white pores between them, the clear plate is one even area, the powder is a heap of small round grains with gaps, and on the chip a thin line lies on a dark ground. Below each stands a property.")
def draw(c):
    page(c, FULL, H)
    S, y0 = 3.0, 1.95
    seeds, pores = crowd(S, S, 30, 5, holes=0.12)
    for k, (head, say) in enumerate((("cup", ["white, breaks", "along the grains"]), ("clear plate", ["clear, hardly", "gets a scratch"]), ("powder", ["fits any shape", "and holds none"]), ("layer on a chip", ["not to be seen,", "keeps metals apart"]))):
        x0 = 0.2 + 3.35 * k
        if k == 0:
            grains(c, cells(seeds, S, S), x0, y0, 1.0, fill=warm, width=0.9, frame=False)
            for x, y, r in pores[::2]:
                oval(c, x0 + x, y0 + y, r, r)
        elif k == 1:
            rect(c, x0, y0, x0 + S, y0 + S, fill=SOLID)
        elif k == 2:
            for x, y in starts(150, S - 0.24, S - 0.24, seed=3, near=0.8):
                c.circle((x0 + 0.12 + x, y0 + 0.12 + y), 0.1, fill=warm(int(100 * x)), color=BORDER, width=0.6)
        else:
            rect(c, x0, y0, x0 + S, y0 + 1.7, fill="#8592A6")
            c.segment((x0, y0 + 1.7), (x0 + S, y0 + 1.7), color="#B45309", width=1.2, layer=MARK)
            words(c, x0 + 1.5, y0 + 2.35, "the layer")
            c.segment((x0 + 1.5, y0 + 2.15), (x0 + 1.5, y0 + 1.76), width=0.8, arrow="->")
            words(c, x0 + 1.5, y0 + 0.8, "chip", colour="#FFFFFF")
        rect(c, x0, y0, x0 + S, y0 + S, width=1.3, layer=MARK)
        words(c, x0 + S / 2, y0 + S + 0.3, r"\textbf{" + head + "}")
        words(c, x0 + S / 2, 1.4, say)
    bar(c, 0.35, 0.4, 1.0, "10 µm")
    says(c, 13.35, 0.35, "model, chosen sizes")
