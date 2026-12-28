"""Q2, Chapter 4, fig:min-three-steps. Three steps along the slope from (-1.00, 0.80) with the factor 0.0002."""
from _q2_04 import BAD, FULL, HYBRID, MB, STRUT, figure, height, land, lines, np, num, page


@figure("q2-04-three-steps-by-hand", size=(FULL, 3.0), kind="graph",
        alt="An enlarged piece of the map near (−1.00, 0.80) with lines of equal height. Four points with the numbers 0 to 3 go upwards on the map and a little to the left. Beside them stand the heights −64.6, −69.4, −73.9 and −77.9.")
def chart(c):
    page(c, FULL, 3.0)
    f = land(c, (-1.09, -0.93), (0.785, 0.905), (1.5, 1.0, 9.65, 7.1125), levels=tuple(range(-90, -48, 2)), xticks=(-1.05, -1, -0.95), yticks=(0.8, 0.85, 0.9), n=80, aside=1.05)
    path = MB.fixed(-1.0, 0.8, 0.0002, most=3)[0]
    assert [round(p[0], 4) for p in path] == [-1.0, -1.0093, -1.0149, -1.0162]
    q = [f(*p) for p in path]
    for a, b in zip(q, q[1:], strict=False):
        c.arrow(a, b, color=HYBRID, width=2.0)
    heights = [height(*p) for p in path]
    assert [round(h, 2) for h in heights] == [-64.63, -69.43, -73.93, -77.94]
    for i, (p, h) in enumerate(zip(q, heights, strict=True)):
        c.point(p, color="ink", r=2.2)
        c.text(p + (0.22, 0.02), STRUT + f"{i}: height {num(h, 1)}", pos="right", gap=0, halo=True, size="footnotesize")
    # the slope at the start, uphill
    _, gx, gy, *_ = MB.surface(*path[0])
    u = np.array([gx, gy]) / np.hypot(gx, gy)
    lines(c, 11.65, 6.3, "$g_x = 46.3$", "$g_y = -148.8$", step=0.5, color=BAD)
    lines(c, 11.65, 5.2, "point uphill,", "to the right and down", color="muted", size="footnotesize")
    c.arrow((11.65, 4.35), np.array([11.65, 4.35]) + 0.8 * u, color=BAD, width=1.8)
    lines(c, 11.65, 2.75, "$\\mathbf{s} = -0.0002\\,\\mathbf{g}$", color=HYBRID)
    lines(c, 11.65, 2.15, "points downhill,", "to the left and up", color="muted", size="footnotesize")
