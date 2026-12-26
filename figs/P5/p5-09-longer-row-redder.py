"""P5, Chapter 9, fig:cfl-longer-row. The wavelength of the band against the number of double bonds."""

from _p5_09 import CAROTENE, EV_NM, FULL, MARK, POLYENES, Frame, W, axes, curve, figure, free_box, line_of_chains, np, page, say, says, visible

H = 3.4


@figure("p5-09-longer-row-redder", size=(FULL, H), kind="graph",
        alt="The wavelength of the band against the number of double bonds in a row. The measured dots rise from 217 nm for two bonds to 504 nm for fifteen, and the rise gets slower. A dashed curve for a free box leaves them after four bonds and reaches 1000 nm near eleven. The field of visible light from 400 to 700 nm is coloured. The dots enter it near eight bonds and stay in its lower part.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (0, 16.5), (150, 1000), (1.5, 1.45, W - 0.4, 7.75))
    n = 60
    for k in range(n):
        a, b = 400 + 300 * k / n, 400 + 300 * (k + 1) / n
        c.polygon([f(0, a), f(16.5, a), f(16.5, b), f(0, b)], color=None, width=0, fill=_pale(visible((a + b) / 2)), layer=1)
    axes(c, f, range(2, 17, 2), range(200, 1001, 200), y="wavelength of the band, nm")
    q = np.linspace(2, 16.4, 200)
    box = EV_NM / np.array([free_box(2 * v, 2 * v - 1) for v in q])
    keep = (box < 1000) & (box > 150)
    curve(c, f, q[keep], box[keep], "ink", 1.2, "dashed")
    a, b = line_of_chains()
    keep = q >= 2.6
    curve(c, f, q[keep], EV_NM / (a + b / q[keep]), CAROTENE, 1.2)
    for k, nm in POLYENES.items():
        c.circle(f(k, nm), 0.09, color="ink", fill="ink", width=0.5, layer=MARK)
    say(c, *f(8.6, 850), "free box", pos="left")
    say(c, *f(12.4, 560), "box with a gap", pos="center", color=CAROTENE)
    say(c, *f(11.1, 405), "11: the carrot dye", size="small")
    say(c, *f(5.3, 300), "measured: dots")
    say(c, *f(0.25, 660), "visible light", size="footnotesize")
    say(c, 1.5, 0.45, "double bonds in one row, $q$", color="mutedtext")
    says(c, W - 0.3, 0.45, "measured dots, computed curves")


def _pale(hue, part=0.72):
    v = [int(hue[k : k + 2], 16) for k in (1, 3, 5)]
    return "#" + "".join(f"{round(x + part * (255 - x)):02X}" for x in v)
