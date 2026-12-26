"""T2, Chapter 3, fig:cdc-staircase. The temperature in 25 cm of brick with 10 cm of wool outside. On screen the interactive cdc-staircase."""

from _t2_03 import BACK, BRICK, COLD, FULL, HEAT, MARK, WOOL_OUT, degrees, falls, figure, flux, graph, hatch, page, rect, says, words


@figure("t2-03-cdc-staircase", size=(FULL, 3.1), kind="graph",
        alt="A cut through a wall with 25 centimetres of brick and 10 centimetres of wool. The temperature falls a little in the air of the room, "
            "gently in the brick from 19.2 to 16.8 degrees, steeply in the wool to 0.3 degrees, and a little in the air outside.")
def views(c):
    page(c, FULL, 3.1)
    j, t = falls(WOOL_OUT, 20, 0)
    assert [round(v, 1) for v in t] == [20.0, 19.2, 16.8, 0.3, 0.0]
    x = [1.6, 2.7, 8.0, 10.12, 11.2]                                 # the walls have 0.212 cm on the page for each centimetre
    y0, y1 = 1.4, 6.9
    up = lambda v: y0 + 0.4 + 4.4 * v / 20                          # noqa: E731
    rect(c, x[0] - 0.7, y0, x[1], y1, colour=None, fill=HEAT, k=0.95, width=0, layer=BACK)
    rect(c, x[3], y0, 12.9, y1, colour=None, fill=COLD, k=0.92, width=0, layer=BACK)
    rect(c, x[1], y0, x[2], y1, colour=BRICK, fill=BRICK, k=0.82, width=1.0, layer=BACK)
    hatch(c, x[2], y0, x[3], y1)
    c.path([(x[0] - 0.7, up(20))] + [(a, up(v)) for a, v in zip(x, t, strict=True)] + [(12.9, up(0))], color=HEAT, width=2.2)
    for a, v in list(zip(x, t, strict=True))[1:4]:
        c.circle((a, up(v)), 0.1, fill=HEAT, color=HEAT, width=0.5, layer=MARK)
    words(c, 0.95, up(20) + 0.4, "20 °C", pos="right")
    words(c, x[1] + 0.12, up(t[1]) + 0.4, f"{t[1]:.1f} °C", pos="right")
    words(c, x[2] - 0.12, up(t[2]) + 0.45, f"{t[2]:.1f} °C", pos="left")
    words(c, x[3] + 0.12, up(t[3]) + 0.4, f"{t[3]:.1f} °C", pos="right")
    words(c, 5.35, 2.1, "brick, 25 cm")
    words(c, 9.06, 1.0, "wool, 10 cm")
    words(c, 1.8, 1.0, "in the room")
    words(c, 11.7, 1.0, "outside")
    words(c, 5.35, 0.45, f"heat flux: {j:.1f} W/m²", colour=HEAT)
    flux(c, (3.2, 3.2), (7.5, 3.2), "heat", width=1.4)
    says(c, 13.2, 0.25, "computed")
