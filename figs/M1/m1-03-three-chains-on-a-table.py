"""M1, Chapter 3, fig:avg-three-chains. Two short chains and a long one, as beads that all stand for the same mass."""

from _m1_03 import FULL, GREY, MASS, NUM, bold, figure, page, rect, say, straight, tint

CHAINS = [2, 2, 8]                                      # beads of 5 kg/mol


@figure("m1-03-three-chains-on-a-table", size=(FULL, 1.75), aspect="auto", kind="particles",
        alt="A table with three chains of beads. Two have two beads and are marked 10 kilograms per mole. One has eight beads and is marked 40 kilograms per mole. A single bead beside them stands for 5 kilograms per mole.")
def three(c):
    page(c, FULL, 1.75)
    rect(c, 0.2, 0.35, 13.2, 4.2, GREY, "#F7F3EA", 0.9)
    y = 3.45
    for n in CHAINS:
        ink = MASS if n > 2 else NUM
        straight(c, 1.2, y, n, 0.78, 0.29, ink, 0.55)
        say(c, 1.2 + 0.78 * (n - 1) + 0.65, y, bold(f"{5 * n} kg/mol"), pos="right", color=ink, size="small")
        y -= 1.12
    c.circle((9.9, 3.45), 0.29, n=24, color=GREY, fill=tint(GREY, 0.6), width=0.9)
    say(c, 10.45, 3.45, "one bead: 5 kg/mol", pos="right", color=GREY)
