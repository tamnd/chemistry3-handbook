"""P5, Chapter 13, fig:sky-opening. Above, the heat light of the Earth in thirteen strips; below, the lines of a cold cloud."""

from _p5_13 import BITE, CO, COOL, FULL, TURN, Frame, base, figure, line_light, page, say, says, side, steps, strips

H = 3.45


@figure("p5-13-opening-looking-down-looking-up", size=(FULL, H), kind="spectrum",
        alt="Two pictures. Above, thirteen steps of heat light between 540 and 1320 per centimetre. The steps from 640 to 740 are much lower than their neighbours on both sides: the bite of carbon dioxide. A small notch stands at 1030. The four steps on the left are hatched. Below, from 0 to 600 gigahertz, five upright lines of carbon monoxide at even distances, the third one the highest.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (500, 1360), (0, 400), (1.3, 5.0, 12.8, 7.75))
    steps(c, f, strips("land"))
    base(c, f, "wavenumber, cm⁻¹", range(500, 1301, 100))
    side(c, f, "", (0, 100, 200, 300, 400))
    say(c, 0.2, 8.45, "looking down: light for each cm⁻¹, mW/m²")
    c.arrow(f(677, 330) + (0, 0.28), f(677, 175), color=BITE, width=1.2)
    say(c, *(f(690, 360) + (0.05, 0.1)), "a bite", color=BITE)
    c.arrow(f(1032, 235) + (0, 0.3), f(1032, 165), color=BITE, width=1.0)
    say(c, *(f(1045, 245) + (0, 0.1)), "a small one", color=BITE)
    says(c, 12.9, 8.45, "measured, hatched: calculated")
    g = Frame(c, (0, 640), (0, 1), (1.3, 1.25, 12.8, 3.1))
    most = max(line_light(j, 10) for j in CO)
    for j in range(1, 6):
        c.segment(g(CO[j], 0), g(CO[j], line_light(j, 10) / most), color=TURN, width=2.0)
        say(c, *(g(CO[j], max(0.14, line_light(j, 10) / most)) + (0.1, 0.0)), rf"$J={j}\rightarrow{j - 1}$", color=TURN, size="footnotesize")
    base(c, g, "frequency, GHz", range(0, 601, 100))
    say(c, 0.2, 3.75, "looking up: carbon monoxide in a cloud of 10 K")
    says(c, 12.9, 3.75, "calculated")
    c.segment((0.2, 4.13), (13.2, 4.13), color=COOL, width=0.3)
