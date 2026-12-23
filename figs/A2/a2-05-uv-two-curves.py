"""A2, Chapter 5, fig:ifr-uv-two-curves. Two isomers in ultraviolet light. 256 nm is measured, the shapes are invented."""

from _a2_05 import FULL, INK, RING, WIDTH, formula, np, page, ph, text

from chb.figlib import figure

H = 2.9


@figure("a2-05-uv-two-curves", size=(FULL, H), kind="spectrum",
        alt="The absorbance from 200 to 320 nanometres. A solid curve for the ring with two neighbouring double bonds has a wide hill at 256. A dashed curve for the ring with separate double bonds falls to zero just above 200 and stays flat.")
def curves(c):
    page(c, FULL, H)
    f = ph.Frame(c, (200, 320), (0, 1.15), box=(0.9, 1.2, WIDTH - 0.4, 6.6))
    f.axes("", "", xticks=range(200, 321, 20), yticks=())
    text(c, 0.1, 7.0, "absorbance", pos="right", gap=0, size="small")
    text(c, (0.5 + WIDTH) / 2, 0.35, "wavelength in nm", size="small")
    v = np.linspace(200, 318, 400)
    hill = np.exp(-(((v - 256) / np.where(v < 256, 20, 15)) ** 2))
    c.path([f(a, b) for a, b in zip(v, hill, strict=True)], width=1.8)
    c.path([f(a, 0.012 + 0.5 * np.exp(-(a - 200) / 4.5)) for a in v], width=1.4, dash="dashed")
    p = f(256, 1.0)
    text(c, p[0], p[1] + 0.32, "256")
    u, y = 0.62, 5.2
    x = f(293, 0)[0]
    formula(c, (x, y), RING, [(0, 1, 2, -1), (1, 2), (2, 3, 2, -1), (3, 4), (4, 5), (5, 0)], unit=u)
    text(c, x + 0.85, y, "a row", pos="right", gap=0, color=INK)
    c.segment((x - 0.7, y - 0.2), tuple(np.array(f(266, 0.64)) + [0.12, 0.05]), width=0.6)
    x, y = f(214, 0)[0], 3.75
    formula(c, (x, y), RING, [(0, 1, 2, -1), (1, 2), (2, 3), (3, 4, 2, -1), (4, 5), (5, 0)], unit=u)
    text(c, x, y + 1.05, "no row")
    c.segment((x - 0.25, y - 0.75), tuple(np.array(f(207, 0.12)) + [0.08, 0.05]), width=0.6)
