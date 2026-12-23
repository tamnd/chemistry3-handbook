"""Q1, Chapter 10, fig:ion-carbon-one-electron. Three distances between two carbon atoms in one scale."""

from _q1_10 import FULL, GREY, INK, SQUARE, figure, page, scale_bar, text, tint

H = 2.5
K = 0.016                                                         # cm for a picometre
ROWS = ((154, 2, "ordinary bond, two electrons"), (292.1, 1, "one electron, 2024"), (335, 0, "two layers of graphite"))


@figure("q1-10-one-electron-between-carbons", size=(FULL, H), kind="drawing",
        alt="Three rows, each with two carbon atoms in the same scale. First row: 154 picometres apart, two dots between them. Second row: 292.1 picometres apart, one dot between them. Third row: 335 picometres apart, no dot, two layers of graphite.")
def carbons(c):
    page(c, FULL, H)
    for i, (d, count, name) in enumerate(ROWS):
        y, x = 5.45 - 1.65 * i, 6.3
        w = d * K
        c.segment((x, y), (x + w, y), color=GREY, width=0.8, dash="solid" if count else "dotted")
        for a in (x, x + w):
            c.circle((a, y), 0.42, n=48, color=INK, width=0.9, fill=tint("#374151", 0.72))
            text(c, a, y, "C", size="small", gap=0)
        for j in range(count):
            c.circle((x + w / 2, y + (0.13 if j else -0.13) * (count - 1)), 0.085, n=24, color=None, fill=SQUARE)
        text(c, 0.2, y, name, pos="right", gap=0)
        c.segment((x, y - 0.62), (x + w, y - 0.62), color=INK, width=0.6, arrow="<->")
        text(c, x + w, y - 0.62, f"{d:g} pm", pos="right", gap=6)
    scale_bar(c, 0.2, 0.4, K * 52.917721)
