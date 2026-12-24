"""F6, Chapter 10, fig:dye-machine. One hundred invented substances and five questions. The still picture of laboratory-as-a-machine."""

from _f6_10 import FULL, GREY, INK, SLIP, SOURCE, TODAY, bold, box, figure, page, rect, say, tint

LEFT = (100, 80, 30, 10, 4, 2)                          # what is left before the first question and after each of the five
ASK = (["Is it new, and", "do we know it?"], ["Does it stain", "a fibre?"], ["Does it hold in", "washing and light?"], ["Can the works", "make it, always", "the same?"], ["Will a dyer", "buy it?"])


@figure("f6-10-laboratory-as-a-machine", size=(FULL, 3.1), aspect="auto", kind="story",
        alt="Six groups of dots from left to right: 100, 80, 30, 10, 4 and 2. Between them stand five questions: is it new and do we know it, does it stain a fibre, does it hold in washing and light, can the works make it, will a dyer buy it. "
            "Under each question an arrow leads down to a shelf: 20, 50, 20, 6 and 2, together 98.")
def machine(c):
    page(c, FULL, 3.1)
    step = 2.28
    for k, n in enumerate(LEFT):
        x = 0.95 + step * k
        for i in range(n):
            row, col = divmod(i, 5)
            c.circle((x + 0.27 * (col - 2), 6.4 - 0.172 * row), 0.075, n=16, color=TODAY if k == 5 else SOURCE, fill=tint(TODAY if k == 5 else SOURCE, 0.3), width=0.5)
        say(c, x, 6.85, bold(str(n)), size="normalsize", color=TODAY if k == 5 else INK)
        if k == 5:
            say(c, x, 5.75, "sold", color=TODAY)
            continue
        gone = n - LEFT[k + 1]
        u = x + step / 2
        c.arrow((u - 0.3, 6.85), (u + 0.32, 6.85), color=INK, width=1.5)
        c.segment((u, 6.6), (u, 1.75), color=SLIP, width=1.3, dash="dashed")
        c.arrow((u, 1.75), (u, 1.3), color=SLIP, width=1.6)
        box(c, u - 1.08, 2.0, u + 1.08, 2.55 + 0.4 * (len(ASK[k]) - 1), "white", "white", 0.4)
        n_lines = len(ASK[k])
        say(c, u, 2.2 + 0.4 * (n_lines - 1), ASK[k], lead=0.4)
        rect(c, u - 0.75, 0.6, u + 0.75, 1.2, GREY, tint(SLIP, 0.8), 0.9)
        say(c, u, 0.9, f"{gone}", size="small", color=SLIP)
    c.segment((0.6, 0.58), (12.85, 0.58), color=GREY, width=2.4)
    say(c, 6.65, 0.27, "the shelf: 98 substances with a description, kept for later; all numbers are invented", color=GREY)
    assert sum(a - b for a, b in zip(LEFT, LEFT[1:], strict=False)) == 98
