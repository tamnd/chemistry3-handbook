"""Q1, Chapter 8, fig:hli-turn-the-charge, the still picture of interactive/turn-the-charge: three costs of helium against the size of the cloud."""

from _q1_08 import INK, KINETIC, NEXT, POTENTIAL, PUSH, TOTAL, bills, frame, page, text

from chb.figlib import figure

H = 3.2


@figure("q1-08-turn-the-charge", size=(NEXT, H), kind="graph",
        alt="Four curves against zeta from 0.8 to 2.6, in hartree. The motion rises ever faster from 0.6 to 6.8. The pull falls as a straight line from minus 3.2 to minus 10.4. The push rises a little, from 0.5 to 1.6. "
            "The sum is a flat bowl with its lowest point, minus 2.848, at zeta equals 1.69. A dashed line marks zeta equals 2.")
def turn(c):
    page(c, NEXT, H)
    f = frame(c, (0.8, 2.6), (-12.5, 7.5), (1.25, 0.95, 11.6, 7.45))
    f.axes(r"\zeta", r"\mathrm{energy}", "", r"\mathit{E}_\mathrm{h}", xticks=(1, 1.5, 2, 2.5), yticks=(-10, -5, 0, 5), over=0.3)
    c.segment(f(0.8, 0), f(2.6, 0), color=INK, width=0.5)
    c.path([f(2, -12.5), f(2, 7.5)], color=INK, width=0.7, dash="dashed")
    for i, (col, word) in enumerate(((KINETIC, "motion"), (POTENTIAL, "pull"), (PUSH, "push"))):
        f.curve(lambda z, i=i: bills(z)[i], 0.8, 2.6, color=col, width=1.6)
        text(c, *f(2.6, bills(2.6)[i]), word, col, "right", gap=3)
    f.curve(lambda z: sum(bills(z)), 0.8, 2.6, color=TOTAL, width=2.2)
    text(c, *f(2.6, sum(bills(2.6))), "sum", INK, "right", gap=3)
    low = 1.6875
    assert round(sum(bills(low)), 3) == -2.848
    c.point(f(low, sum(bills(low))), r=2.8, color=INK)
    text(c, *f(low, sum(bills(low))), r"$\zeta = 1.69$: $-2.848$", INK, "below", gap=6)
