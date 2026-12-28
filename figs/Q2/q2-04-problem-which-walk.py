"""Q2, Chapter 4, fig:min-problem-walks. Three walks from (-1.00, 0.80) without their names."""
from _q2_04 import FULL, INK, MB, STRUT, figure, land, page, track


@figure("q2-04-problem-which-walk", size=(FULL, 2.6), kind="graph",
        alt="Three small maps of the left valley with one walk each. Walk 1 goes to and fro in many short pieces, with a sharp corner after each. Walk 2 has 9 steps, long and short ones, that turn smoothly into the valley. Walk 3 is a chain of points that lie close together along the bottom of the valley.")
def chart(c):
    page(c, FULL, 2.6)
    for i, path in enumerate((MB.search(-1.0, 0.8)[0], MB.learned(-1.0, 0.8)[0], MB.fixed(-1.0, 0.8, 0.0002)[0])):
        x = 0.15 + 4.5 * i
        f = land(c, (-1.25, -0.4), (0.7, 1.6), (x, 0.9, x + 4.2, 6.2), levels=(-140, -130, -120, -100, -80, -60, -40, 0), n=90)
        track(c, f, path, INK, width=0.9, r=1.5)
        c.text((x + 2.1, 0.45), STRUT + f"walk {i + 1}", gap=0)
