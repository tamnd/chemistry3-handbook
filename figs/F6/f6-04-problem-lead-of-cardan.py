"""F6, Chapter 4, fig:phg-lead. What 6.50 kg of lead gain: a thirteenth as Cardan has it, yellow oxide, and red lead."""

from _f6_04 import GREY, SOURCE, TODAY, box, ch, figure, gain, page, say, tint


LEAD = 6.50
assert [round(v, 3) for v in (LEAD / 13, LEAD * gain("Pb", 1, 1) / 100, LEAD * gain("Pb", 3, 4) / 100)] == [0.500, 0.502, 0.669]


@figure("f6-04-problem-lead-of-cardan", size=(4.77, 1.95), aspect="auto", kind="graph",
        alt="Three bars in kilograms. Cardan, a thirteenth: 0.500. Yellow oxide PbO: 0.502. Red lead Pb3O4: 0.669.")
def problem_lead_of_cardan(c):
    page(c, 4.77, 1.95)
    at = lambda v: 4.1 + 10.2 * v
    for y, name, value, colour in ((3.95, "Cardan, one thirteenth", LEAD / 13, SOURCE), (2.8, f"yellow oxide, {ch('PbO')}", LEAD * gain("Pb", 1, 1) / 100, TODAY), (1.65, f"red lead, {ch('Pb3O4')}", LEAD * gain("Pb", 3, 4) / 100, TODAY)):
        say(c, 3.9, y, name, pos="left")
        box(c, at(0), y - 0.36, at(value), y + 0.36, tint(colour, 0.55), colour, 1.0)
        say(c, at(value) - 0.15, y, f"{value:.3f} kg", pos="left")
    c.path([(at(0), 0.95), (at(0.75), 0.95)], color=GREY, width=1.0)
    for v in (0, 0.2, 0.4, 0.6):
        c.segment((at(v), 0.87), (at(v), 1.03), color=GREY, width=1.0)
        say(c, at(v), 0.58, f"{v:.1f}", color=GREY)
    say(c, 3.55, 0.58, "gain of 6.50 kg, in kg", pos="left", color=GREY)
