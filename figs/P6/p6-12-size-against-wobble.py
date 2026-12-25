"""P6, Chapter 12, fig:ups-size. The wobble of the temperature of a cube of water against its edge."""

from _p6_12 import ENERGY, FULL, GREY, SMALL, cube_wobble, logs, page, words

from chb.figlib import figure


@figure("p6-12-size-against-wobble", size=(FULL, 3.0), kind="graph",
        alt="Both scales in powers of ten: the edge from 1 nm to 1 mm and the wobble from 10 K down to a hundred-millionth. A "
        "straight falling line, broken below 2 nm. Marks: 3.3 K at 3 nm, 0.54 K at 10 nm, 0.017 K at 100 nm, 0.0005 K at 1 "
        "micrometre.")
def f(c):
    page(c, FULL, 3.0)
    at = logs(c, (1.6, 1.35, 12.9, 6.7), -9, -3, -9, 1, "edge of the cube", "wobble of the temperature in K",
              xnames=[r"1\,\mathrm{nm}", r"10\,\mathrm{nm}", r"100\,\mathrm{nm}", r"1\,\text{µm}", r"10\,\text{µm}", r"100\,\text{µm}",
                          r"1\,\mathrm{mm}"])
    c.segment(at(1.44e-9, cube_wobble(1.44e-9)), at(2e-9, cube_wobble(2e-9)), color=ENERGY, width=2.0, dash="dashed")
    c.segment(at(2e-9, cube_wobble(2e-9)), at(1e-3, cube_wobble(1e-3)), color=ENERGY, width=2.2)
    for e, s in ((3e-9, "3.3 K"), (1e-8, "0.54 K"), (1e-7, "0.017 K"), (1e-6, "0.0005 K"), (1e-3, "")):
        x, y = at(e, cube_wobble(e))
        c.segment((x - 0.1, y - 0.1), (x + 0.1, y + 0.1), color=ENERGY, width=1.6)
        if s:
            words(c, x + 0.25, y + 0.12, s, pos="right")
    x, y = at(1e-3, cube_wobble(1e-3))
    words(c, x - 0.35, y - 0.12, "$2\\times10^{-8}$ K", pos="left")
    words(c, 3.4, 2.2, "computed", size=SMALL, color=GREY)
    assert [f"{cube_wobble(e):.2g}" for e in (1e-8, 1e-7, 1e-6, 1e-3)] == ["0.54", "0.017", "0.00054", "1.7e-08"]
