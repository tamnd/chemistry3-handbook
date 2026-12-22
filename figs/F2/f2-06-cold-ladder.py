"""F2, Chapter 6, fig:bat-cold-ladder. Four temperatures that hold by themselves or are the room, on one scale, with what a person needs for each."""

from _f2_06 import COLD, HOT, WARM

from chb.figlib import FULL, figure

STEPS = ((20, "room", "", WARM), (0, "ice with water", "dry hands", COLD), (-78.5, "dry ice", "dry cold gloves, eyes covered, moving air", "#1D4ED8"),
         (-196, "liquid nitrogen", "dry cold gloves, eyes covered, moving air", HOT))


@figure("f2-06-cold-ladder", size=(FULL, 2.9), kind="graph",
        alt="A scale of temperature that stands upright, from 20 °C down to −200 °C. Marks show the room at 20 °C, ice with water at 0 °C, dry ice at −78.5 °C and liquid nitrogen at −196 °C. "
            "Beside dry ice and nitrogen stands what a trained person needs: dry gloves for the cold, covered eyes, and moving air.")
def ladder(c):
    c.view(0, 16, -0.4, 7.4)

    def y(t):
        return 6.4 + (t - 20) / 220 * 6.4
    c.segment((2.0, y(-200)), (2.0, y(20)), width=1.4)
    for t in (0, -50, -100, -150, -200):
        c.segment((1.85, y(t)), (2.0, y(t)), width=0.9)
        c.text((1.6, y(t)), f"{t}".replace("-", "\u2212"), pos="left", gap=0, size="small")
    c.text((2.0, 7.1), "°C", gap=0, size="small")
    for t, name, needs, colour in STEPS:
        c.circle((2.0, y(t)), 0.14, fill=colour, color=None)
        c.segment((2.0, y(t)), (3.0, y(t)), width=1.4, color=colour)
        c.text((3.2, y(t)), name + ", " + f"{t:g} °C".replace("-", "\u2212"), pos="right", gap=0, size="small", color=colour if colour != WARM else "ink")
        if needs:
            c.text((8.4, y(t)), needs, pos="right", gap=0, size="small")
