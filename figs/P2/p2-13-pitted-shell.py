"""P2, Chapter 13, fig:sea-pitted-shell. Below and above a saturation of one: which stream of ions is ahead."""

from _p2_13 import ACID, CARB, MARK, WATER, shell, tint

from chb.figlib import BACK, FULL, figure


@figure("p2-13-pitted-shell", size=(FULL, 2.2), kind="drawing",
        alt="Three drawings of one shell in water, each with arrows. Saturation above 1: thick arrows of ions to the shell and "
            "thin ones away, the shell is whole. Equal to 1: arrows of the same thickness. Below 1: thin arrows to the "
            "shell and thick ones away, the shell has seven holes.")
def pitted_shell(c):
    for i, (words, to, off, pits) in enumerate((("\\Omega > 1", 2.4, 0.8, 0), ("\\Omega = 1", 1.5, 1.5, 0), ("\\Omega < 1", 0.8, 2.4, 1))):
        x = 2.1 + 4.3 * i
        c.path([(x - 1.95, 0.7), (x + 1.95, 0.7), (x + 1.95, 4.1), (x - 1.95, 4.1)], closed=True, color="muted", width=0.5,
               fill=tint(WATER, 0.85), layer=BACK)
        shell(c, x, 1.0, 1.35, pits)
        c.arrow((x - 1.3, 3.8), (x - 0.75, 2.75), color=MARK, width=to)
        c.arrow((x + 0.75, 2.75), (x + 1.3, 3.8), color=ACID, width=off)
        c.label((x, 0.35), words, pos="center", color=(CARB if i < 2 else ACID))
        c.text((x, 3.75), ("it can grow", "nothing gained", "it dissolves")[i], pos="center")
