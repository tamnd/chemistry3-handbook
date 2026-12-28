"""M3, Chapter 11, Wrong ideas. Two bars with the same formula and the same purity, one without and one with pores."""

# names
from _m3 import CERAMIC, CRACK, LINE, arrow, page, rect, says, words
from _m3_11 import oval, warm
from _micro import cells, grains, starts

from chb.figlib import FULL, MARK, figure
# end

H = 2.0


@figure("m3-11-error-purity-is-enough", size=(FULL, H), kind="drawing",
        alt="Two bars of the same oxide, each pulled at both ends with the same force. The left one has small even grains and no pores and stays whole. The right one has a row of pores across it, and a crack goes from pore to pore.")
def draw(c):
    page(c, FULL, H)
    w, h = 4.4, 1.9
    for k, mid in enumerate((3.4, 10.05)):
        x0, y0 = mid - w / 2, 1.75
        seeds = starts(62, w, h, seed=6 + k, near=0.72)
        grains(c, cells(seeds, w, h), x0, y0, 1.0, fill=warm, color=CERAMIC, width=0.8)
        rect(c, x0, y0, x0 + w, y0 + h, width=1.4)
        for s in (-1, 1):
            arrow(c, mid + s * (w / 2 + 0.05), y0 + h / 2, mid + s * (w / 2 + 0.8), y0 + h / 2)
        if k:
            way = [(0.0, 0.0), (0.05, 0.3), (-0.06, 0.68), (0.08, 1.05), (-0.03, 1.45), (0.04, 1.9)]
            c.path([(mid + u, y0 + v) for u, v in way], color=CRACK, width=2.2, layer=MARK)
            for u, v in way[1:-1]:
                oval(c, mid + u, y0 + v, 0.11, 0.13, width=1.1, layer=MARK, color=LINE)
        words(c, mid, y0 + h + 0.42, r"$\mathrm{Al_2O_3}$, 99.9 \%")
        words(c, mid, 1.2, ("no pores: it holds", "a row of pores: it breaks")[k])
    says(c, 13.35, 0.4, "drawn")
