"""P1, Chapter 13, fig:gas-press-the-box. Forty balls in a box, and in half the box: twice the hits, each as strong."""

from _p1_13_box import H, counter, crowd, mean, same_in

from chb.figlib import FULL, figure

assert same_in("press-the-box")


@figure("p1-13-press-the-box", size=(FULL, 3.5), kind="particles",
        alt="Two boxes with 40 balls and a piston on the right. Beside each box is a line for 100 picoseconds with a tick "
            "for each hit on the piston. In half the length there are about twice as many ticks, and they are as high as "
            "before.")
def press_the_box(c):
    for i, L in enumerate((24.0, 12.0)):
        y = -27.0 * i
        rate, _, bar = mean(L, 300)
        crowd(c, 0, y, L, 300)
        counter(c, 36, y + 7.5, L, 300, 44, 10)
        c.text((58, y + H - 0.4), "each hit on the piston in 100 ps" if i == 0 else "", size="footnotesize")
        c.text((58, y + 2.2), f"mean: {rate:.0f} hits in 1 ns, {bar:.2f} bar")
        c.text((L / 2, y - 1.8), f"{L:.0f} nm")
