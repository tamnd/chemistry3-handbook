"""M3, Chapter 12, section 4. The stress in three fibres of different length."""

# names
from _m3 import CRACK, page, says, words
from _m3_12 import FIBRE, thread

from chb.figlib import BACK, FULL, figure, tint
# end

H = 3.2


@figure("m3-12-too-short-to-break", size=(FULL, H), aspect="auto", kind="graph",
        alt="The stress along three fibres, as a share of their strength. A fibre of a quarter of the critical length: a small triangle up to a quarter. One critical length: a triangle that just reaches the strength in the middle. Four critical lengths: a rise, a long flat top at the strength, a fall. The dashed level line is the strength.")
def three(c):
    page(c, FULL, H)
    base, top, unit = 1.75, 5.6, 1.7
    c.segment((1.6, top), (13.0, top), color=CRACK, width=1.2, dash="dashed", layer=BACK)
    words(c, 1.55, top + 0.35, "the thread breaks", pos="right", colour=CRACK)
    c.path([(1.6, base), (13.2, base)], arrow="->", width=1.0)
    c.path([(1.6, base), (1.6, top + 1.2)], arrow="->", width=1.0)
    words(c, 1.35, top + 1.5, "stress in the thread", pos="right", colour="mutedtext")
    for v, t in ((0, "0"), (0.5, r"50\%"), (1, r"100\%")):
        words(c, 1.5, base + v * (top - base), t, pos="left")
    for x, n, t, note in ((2.5, 0.25, r"$\ell_\mathrm{c}/4$", "slips out"), (3.95, 1.0, r"$\ell_\mathrm{c}$", "just at the limit"), (6.35, 4.0, r"$4\,\ell_\mathrm{c}$", "carries its full load")):
        w = n * unit
        h = min(1.0, n) * (top - base)
        r = min(unit / 2, w / 2)
        pts = [(x, base), (x + r, base + h), (x + w - r, base + h), (x + w, base)]
        c.path(pts, closed=True, color=None, width=0, fill=tint(FIBRE, 0.8), layer=BACK)
        c.path(pts, color=FIBRE, width=2.0)
        thread(c, x, base - 0.28, x + w, base - 0.28, wide=0.2)
        words(c, x + w / 2, base - 0.72, t)
        if n > 1:
            words(c, x + w / 2, base + 1.9, note, colour="mutedtext")
    words(c, 2.72, base + 1.45, ["slips", "out"], colour="mutedtext")
    says(c, 13.35, 0.25, "model with a constant shear stress at the face")
