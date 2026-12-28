"""P5, Chapter 14, fig:unk-teeth-as-a-ruler. The strip of bottle A with two rulers under it."""

from _p5_14 import BLUE, FULL, RED, WRONG, figure, hook, cross, lines, page, say, says, strip

H = 2.55


@figure("p5-14-teeth-as-a-ruler", size=(FULL, H), kind="graph",
        alt="A strip with teeth from 2060 to 2140. Below it lies a ruler with a mark each 4.1, and each mark stands under a tooth. A second ruler with a mark each 5 meets a tooth only now and then.")
def draw(c):
    page(c, FULL, H)
    x = strip(c, "co", 3.75, 2.2, 2066, 2142, range(2070, 2141, 10), "A", strips=["2", "3"])
    p = lines("co")
    step = (p["P1"] - p["P16"]) / 15
    assert abs(step - 4.12) < 0.01, step
    for y, d, colour, ok in ((2.35, step, BLUE, True), (1.1, 5.0, RED, False)):
        c.rounded_rect(x(2067), y - 0.12, x(2140.3), y + 0.42, 0.05, color=colour, width=0.8)
        k = 0
        while p["P1"] - k * d > 2067.5:
            u = x(p["P1"] - k * d)
            c.segment((u, y + 0.42), (u, y + 0.14), color=colour, width=1.2)
            k += 1
        say(c, 0.1, y - 0.42, f"a mark each {d:.1f} cm⁻¹", color=colour)
        (hook if ok else cross)(c, x(2066) - 0.35, y + 0.17)
    says(c, 13.3, 0.15, "measured strip, drawn rulers")
    say(c, 13.3, 3.05, "wavenumber, cm⁻¹", pos="left", color="mutedtext")
