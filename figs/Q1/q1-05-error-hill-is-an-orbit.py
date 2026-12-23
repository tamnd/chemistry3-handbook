"""Q1, Chapter 5, fig:hat-error-hill-is-an-orbit. Left, crossed out: a track at 53 pm. Right: the radial distribution with a stripe of 10 pm."""

from _q1_05 import INK, MOST, SQUARE, WALL, cross, electron, frame, np, page, proton, share, shell, text, under

from chb.figlib import figure

H = 2.4
assert round(100 * share(1, 0, 48, 58)) == 10


@figure("q1-05-error-hill-is-an-orbit", size=(MOST, H), kind="drawing",
        alt="Left, crossed out: an electron on a circle around a nucleus, marked 53 picometres. Right: the radial distribution of 1s from 0 to 250 picometres with a dark stripe between 48 and 58 picometres, marked 10 per cent.")
def track(c):
    page(c, MOST, H)
    x, y = 2.5, 3.35
    c.circle((x, y), 1.45, n=90, color=WALL, width=1.3)
    proton(c, x, y)
    electron(c, x + 1.45 * np.cos(0.9), y + 1.45 * np.sin(0.9), r=0.19)
    cross(c, x - 1.75, y - 1.6, x + 1.75, y + 1.6)
    text(c, x, 1.1, "a track at 53 pm", INK, size="small")
    f = frame(c, (0, 250), (0, 11), (6.2, 1.1, 10.7, 4.9))
    f.axes("r", "P", "pm", "nm^{-1}", xticks=(0, 50, 100, 150, 200), yticks=(0, 5, 10), over=(0.2, 0.3))
    g = lambda r: 1e3 * float(shell(1, 0, r))
    under(c, f, g, 0, 250)
    under(c, f, g, 48, 58, k=0.15)
    c.path([f(r, g(r)) for r in np.linspace(0, 250, 160)], color=SQUARE, width=1.8)
    text(c, *f(88, 9.4), r"dark stripe: 10 \%", INK, "right", gap=0)
    text(c, *f(125, 7.4), r"elsewhere: 90 \%", INK, "right", gap=0)
