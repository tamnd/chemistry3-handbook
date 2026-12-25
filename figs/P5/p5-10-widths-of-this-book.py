"""P5, Chapter 10, fig:wid-widths. Twelve lines, their widths, and the reason that wins."""

from _p5_10 import FLY, FULL, GREY, LIFE, MEET, PER_ATM, W, figure, page, say, says, table, width_of_life, width_of_motion

H = 3.6


def e(v):
    k = 0
    while v < 1:
        v, k = v * 10, k + 1
    return rf"${v:.0f} \times 10^{{-{k}}}$" if k > 3 else None


ROWS = (("HCl, shaking in empty space", width_of_life(0.026), "life", LIFE), ("CO, turning, in a cold cloud, 10 K", width_of_motion(3.845, 27.995, 10), "motion", FLY),
        ("CO, turning, thin gas, 298 K", width_of_motion(3.845, 27.995), "motion", FLY), (r"CO$_2$, shaking, thin gas", width_of_motion(2349, 43.99), "motion", FLY),
        ("CO, shaking, thin gas", width_of_motion(2143, 27.995), "motion", FLY), (r"CH$_4$, shaking, thin gas", width_of_motion(3019, 16.03), "motion", FLY),
        ("iodine, electron, thin gas", width_of_motion(18800, 253.8), "motion", FLY), ("sodium, yellow, 2000 K", width_of_motion(16973.37, 22.99, 2000), "motion", FLY),
        ("CO, third step, normal pressure", PER_ATM["R7"], "meetings", MEET), ("CO, electron, thin gas", width_of_motion(64748, 27.995), "motion", FLY),
        ("a state that lives 1 ps", width_of_life(1e-12), "life", LIFE), ("a swing pushed every 0.1 ps", 2 * width_of_life(1e-13), "meetings", MEET))
VALUES = [v for _, v, _, _ in ROWS]
assert VALUES == sorted(VALUES) and len(ROWS) == 12


@figure("p5-10-widths-of-this-book", size=(FULL, H), kind="drawing",
        alt="A table with twelve lines from narrow to wide. Hydrogen chloride in empty space, two ten-billionths of a wave per centimetre, by its life. Carbon monoxide that turns, two millionths in a cloud of 10 kelvin and nine millionths at 298 kelvin, by motion. Shaking lines of thin gases, 0.004 to 0.009, by motion. Iodine 0.015 and sodium in a flame 0.11, by motion. Carbon monoxide at normal pressure 0.13, measured, by meetings. An electron line of carbon monoxide 0.15, by motion. A state of one picosecond 5.3, by its life. A swing pushed every tenth of a picosecond 106, by meetings.")
def draw(c):
    page(c, FULL, H)
    rows = [["the line", "width, cm⁻¹", "what wins"]]
    for name, v, why, _ in ROWS:
        rows.append([name, e(v) or (f"{v:.0f}" if v > 50 else f"{v:.2g}"), why])
    mids = table(c, 0.2, H * 2.54 - 0.1, (6.6, 3.4, 3.0), rows, h=0.64, align="lrl")
    for y, (_, _, why, colour) in zip(mids[1:], ROWS, strict=True):
        c.circle((12.4, y), 0.13, n=20, color=colour, fill=colour if why != "motion" else "white", width=1.6)
    say(c, 0.3, 0.28, "the one at normal pressure is measured", pos="right", color=GREY)
    says(c, W - 0.2, 0.28, "calculated, the other eleven")
