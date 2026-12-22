"""P2, Chapter 8, fig:pro-strong-weak-grid. Strong and weak, dilute and concentrated: two different questions."""

from _p2_08 import PROTON, places

from chb.figlib import FULL, figure, tint

W, H, R = 5.6, 3.0, 0.21
GREY = "#C9CED6"
BOXES = {("strong", "dilute"): (0, 5), ("strong", "concentrated"): (0, 25),
         ("weak", "dilute"): (3, 2), ("weak", "concentrated"): (20, 5)}      # whole molecules, split ones
# one constant fits both boxes of the weak acid, as near as whole numbers can: 2 x 2 / 3 and 5 x 5 / 20
assert abs((2 * 2 / 3) / (5 * 5 / 20) - 1) < 0.1


@figure("p2-08-strong-weak-grid", size=(FULL, 3.45), kind="particles",
        alt="Four boxes of the same size. Top: a strong acid, dilute with 5 plus ions and 5 minus ions, concentrated "
            "with 25 of each and no whole molecule. Bottom: a weak acid, dilute with 3 whole molecules and 2 pairs of "
            "ions, concentrated with 20 whole molecules and 5 pairs of ions.")
def strong_weak_grid(c):
    for (kind, much), (whole, split) in BOXES.items():
        x0 = 0 if much == "dilute" else W + 0.9
        y0 = 0 if kind == "weak" else H + 0.75
        c.path([(x0, y0), (x0 + W, y0), (x0 + W, y0 + H), (x0, y0 + H)], closed=True, width=0.9, fill="#F7F9FB")
        pts = places(whole + 2 * split, (x0 + 0.42, y0 + 0.36, x0 + W - 0.42, y0 + H - 0.36), 0.66, seed=split + whole)
        for k, (x, y) in enumerate(pts):
            if k < whole:                              # a whole molecule: the big ball and its proton
                c.circle((x - 0.07, y), R, n=36, fill=GREY, width=0.6)
                c.circle((x + 0.2, y), 0.11, n=24, fill=tint(PROTON, 0.25), width=0.6)
            elif k < whole + split:                    # what stays, with its charge
                c.circle((x, y), R, n=36, fill=GREY, width=0.6)
                c.segment((x - 0.1, y), (x + 0.1, y), width=1.1)
            else:                                      # the oxonium ion
                c.circle((x, y), 0.18, n=36, fill=tint(PROTON, 0.25), width=0.6)
                c.segment((x - 0.09, y), (x + 0.09, y), width=1.1)
                c.segment((x, y - 0.09), (x, y + 0.09), width=1.1)
        if kind == "strong":
            c.text((x0 + W / 2, y0 + H + 0.12), much, pos="above", gap=0)
        words = f"{split} of {whole + split} split"
        c.text((x0 + W / 2, y0 - 0.1), words, pos="below", tick=True, gap=0)
    for kind, y in (("weak", H / 2), ("strong", H + 0.75 + H / 2)):
        c.text((-0.25, y), kind, pos="left", gap=0)
    y, x = -0.95, 0.6
    c.circle((x - 0.07, y), R, n=36, fill=GREY, width=0.6)
    c.circle((x + 0.2, y), 0.11, n=24, fill=tint(PROTON, 0.25), width=0.6)
    c.text((x + 0.4, y), "whole molecule HA", pos="right", tick=True)
    x = 5.3
    c.circle((x, y), R, n=36, fill=GREY, width=0.6)
    c.segment((x - 0.1, y), (x + 0.1, y), width=1.1)
    c.label((x + 0.3, y), "\\mathrm{A^-}", pos="right", tick=True)
    x = 7.8
    c.circle((x, y), 0.18, n=36, fill=tint(PROTON, 0.25), width=0.6)
    c.segment((x - 0.09, y), (x + 0.09, y), width=1.1)
    c.segment((x, y - 0.09), (x, y + 0.09), width=1.1)
    c.label((x + 0.3, y), "\\mathrm{H_3O^+}", pos="right", tick=True)
    c.view(-1.5, 2 * W + 1.0, -1.3, 2 * H + 1.4)
