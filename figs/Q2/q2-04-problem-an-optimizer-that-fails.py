"""Q2, Chapter 4, fig:min-problem-output. The last eight of 60 calculations with five marks. The numbers are invented."""
from _q2_04 import FULL, KJ, STRUT, card, figure, num, page, table

ROWS = ((53, -7.6, 1.2, 3.8, 0.9, 3.1), (54, 7.2, 1.1, 3.6, 0.9, 3.0), (55, -7.4, 1.3, 3.9, 0.9, 3.2), (56, 7.7, 1.2, 3.7, 0.9, 3.1),
        (57, -7.1, 1.1, 3.6, 0.8, 2.9), (58, 7.5, 1.2, 3.8, 0.9, 3.1), (59, -7.8, 1.3, 3.9, 1.0, 3.2), (60, 7.4, 1.2, 3.7, 0.9, 3.1))


@figure("q2-04-problem-an-optimizer-that-fails", size=(FULL, 2.75), kind="drawing",
        alt="A table of the calculations 53 to 60. The change of the energy is about plus or minus 7.5 millionths of a hartree, with the sign changing each time, and the mark is 1.0. The mean slope is about 1.2 with mark 3.0 and the largest 3.8 with mark 4.5. The mean step is 0.9 pm with mark 0.12 and the largest 3.1 pm with mark 0.18.")
def drawing(c):
    page(c, FULL, 2.75)
    card(c, 0.15, 0.2, 13.3, 6.85, color="ink", width=0.9)
    assert all(abs(abs(r[1]) * 1e-6 * KJ - 0.02) < 0.0015 for r in ROWS)
    body = [["", "change of", "mean", "largest", "mean", "largest"], ["number", "energy", "slope", "slope", "step", "step"], ["", "$10^{-6}\\,E_\\mathrm{h}$", *(["$10^{-4}\\,E_\\mathrm{h}$/bohr"] * 2), "pm", "pm"]]
    body += [[str(r[0]), num(r[1], 1), *(num(v, 1) for v in r[2:])] for r in ROWS]
    body += [["mark", "1.0", "3.0", "4.5", "0.12", "0.18"]]
    table(c, 0.35, 6.7, (1.7, 2.5, 2.6, 2.6, 1.6, 1.75), body, h=0.525, head=False, lines_at=(3, 11), colors={(i, j): "muted" for i in range(3) for j in range(6)})
