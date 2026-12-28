"""Q2, Chapter 13, fig:aga-which-missing. The folder of an invented study with two programs, for the check."""
from _q2_13 import FORCE, FULL, GREY, INK, card, figure, lines, page, tint, tt

LEFT = (("first-page.txt", 0), ("input-a.txt", 0), ("versions.txt", 0), ("table.txt", 1), ("sums.txt", 1))
RAW = (("raw/a-shape-1.txt", 1), ("raw/a-shape-2.txt", 1), ("raw/a-shape-3.txt", 1), ("raw/b-shape-1.txt", 1), ("raw/b-shape-2.txt", 1), ("raw/b-shape-3.txt", 1))


@figure("q2-13-check-which-file-is-missing", size=(FULL, 2.4), kind="drawing",
        alt="A folder with eleven files. Left: first-page.txt, input-a.txt, versions.txt, table.txt, sums.txt. Right, in the folder raw: a-shape-1, a-shape-2, a-shape-3 and b-shape-1, b-shape-2, b-shape-3. Below the note: program A gives the shapes, program B gives the energy of each shape.")
def chart(c):
    page(c, FULL, 2.4)
    card(c, 0.6, 1.15, 12.86, 5.95, color=FORCE, fill=tint(FORCE, 0.93))
    for k, (name, kind) in enumerate(LEFT):
        y = 5.4 - 0.86 * k
        card(c, 1.0, y - 0.32, 5.2, y + 0.32, color=INK, fill=GREY if kind else "white", r=0.08)
        lines(c, 3.1, y, tt(name))
    for k, (name, kind) in enumerate(RAW):
        y = 5.45 - 0.75 * k
        card(c, 7.2, y - 0.29, 12.4, y + 0.29, color=INK, fill=GREY, r=0.08)
        lines(c, 9.8, y, tt(name))
    lines(c, 6.73, 0.6, "Program A gives the shapes. Program B gives the energy of each shape.", color="muted")
