"""M3, Chapter 1, Wrong ideas. Three jobs, three winners."""

# names
from _m3 import CERAMIC, METAL, POLYMER, RIGHT, cross, hook, page, rect, says, words
from _m3_01 import table

from chb.figlib import BACK, FULL, figure, tint
# end

H = 2.25


@figure("m3-01-error-best-material", size=(FULL, H), kind="drawing", aspect="auto",
        alt="A table of three jobs and three materials. For the front of a phone glass wins, for the frame an alloy of aluminium, for the soft cover silicone rubber. Each of them loses in the other two rows.")
def draw(c):
    page(c, FULL, H)
    xs = [0.25, 3.85, 7.05, 10.25, 13.35]
    ys = [4.75, 3.65, 2.55, 1.45]
    for x, w, colour in zip(xs[1:], ("glass", "aluminium alloy", "soft plastic"), (CERAMIC, METAL, POLYMER)):
        words(c, x + 0.08, 5.1, rf"\textbf{{{w}}}", pos="right", gap=0, colour=colour)
    table(c, xs, ys, ((["front: clear,", "harder than a key"],), (["frame: holds all,", "does not stay bent"],), (["cover: gives way", "by 2 mm or more"],)))
    reasons = ((1, "clear, 5.5"), (0, "not clear"), (0, "scratched")), ((0, "cracks"), (1, "stiff, tough"), (0, "bends")), ((0, "cracks"), (0, "too stiff"), (1, "springs back"))
    for r, row in enumerate(reasons):
        y = (ys[r] + (ys + [0.35])[r + 1]) / 2
        for k, (good, why) in enumerate(row):
            x = xs[k + 1] + 0.3
            if good:
                rect(c, xs[k + 1] - 0.05, y - 0.48, xs[k + 2] - 0.2, y + 0.48, colour=None, width=0, fill=tint(RIGHT, 0.88), layer=BACK)
                hook(c, x, y)
            else:
                cross(c, x, y, r=0.13, width=1.4)
            words(c, x + 0.35, y, why, pos="right", gap=0)
    says(c, 13.35, 0.3, "our own marks")
