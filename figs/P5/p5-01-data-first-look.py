"""P5, Chapter 1, fig:wlt-data-first-look. Five strips of the pen of 1960, each with an axis of its own."""

from _p5_01 import FULL, SHAKE, figure, page, pen, record, say, says

H = 3.6
UM, THZ, MEV, CM = (lambda k: 1e4 / k), (lambda k: k * 0.0299792458), (lambda k: k / 8.06554), (lambda k: k)
STRIPS = (("A", "co2", 1, UM, ("wavelength,", "µm"), (14.2, 15.8), (14.4, 14.8, 15.2, 15.6), (14.385, 14.724)),
          ("B", "co", 2, CM, ("wavenumber,", r"$\text{cm}^{-1}$"), (2184.5, 2112.5), (2180, 2160, 2140, 2120), ()),
          ("C", "c2h2", 1, THZ, ("frequency,", "THz"), (20.38, 23.73), (20.5, 21, 21.5, 22, 22.5, 23, 23.5), (22.070, 22.707)),
          ("D", "nh3", 2, MEV, ("energy of one", "photon, meV"), (103.7, 123.7), (105, 110, 115, 120), ()),
          ("E", "ch4", 1, CM, ("wavenumber,", r"$\text{cm}^{-1}$"), (1209, 1407), (1220, 1260, 1300, 1340, 1380), ()))


@figure("p5-01-data-first-look", size=(FULL, H), kind="graph",
        alt="Five traced curves of a pen, one below the other, with the letters A to E. A has one broad deep place near 14.97 micrometres with fine teeth at both sides. B has large teeth at nearly equal distances with one missing in the middle. C is deep in the middle near 21.9 terahertz, with teeth at both sides. D has groups of teeth with two gaps. E is deepest near 1306 and has groups of teeth on both sides. Two small triangles stand below A and two below C.")
def draw(c):
    page(c, FULL, H)
    for k, (name, gas, strip, turn, words, (left, right), ticks, marks) in enumerate(STRIPS):
        y = 7.62 - 1.765 * k

        def x(v, a=left, b=right):
            return 0.8 + 10.1 * (v - a) / (b - a)
        trace = record(gas, strip)
        assert all(0.8 <= x(turn(t[0])) <= 10.9 for t in trace), (name, trace[0][0], trace[-1][0])
        pen(c, trace, lambda v, x=x, turn=turn: x(turn(v)), y, y + 1.12, width=0.3)
        c.arrow((0.7, y - 0.12), (11.2, y - 0.12), width=0.8)
        for t in ticks:
            c.tick((x(t), y - 0.12), (0, 1))
            say(c, x(t), y - 0.37, f"{t:g}", pos="center", size="footnotesize")
        for t in marks:
            c.polygon([(x(t), y + 0.12), (x(t) - 0.1, y - 0.1), (x(t) + 0.1, y - 0.1)], color=SHAKE, width=0.6, fill=SHAKE)
        say(c, 0.1, y + 0.6, name, size="normalsize")
        for line, high in zip(words, (0.12, -0.24), strict=True):
            say(c, 11.35, y + high, line, color="mutedtext", size="footnotesize")
    says(c, 13.4, 8.75, "measured")
