"""P10, Chapter 6, opening and Section 6.1. Energy and mass: three views, two bodies, a sip of tea, a few broken places, and a check."""

# names
from _p10_06 import BETA, FILL, FULL, GAMMA, GREY, LINE, MAIN, MARK, METAL, cross, dot, figure, grid, math, page, panel, person, random, rect, says, stone, tint, words
# end

WARM = "#B45309"
GRAY = 1 / 4184                                 # degrees from 1 J in 1 kg of water
SIP = 20 * 13 / 70_000                          # degrees from 20 g of tea that cools by 13 degrees, in 70 kg
assert round(GRAY, 5) == 0.00024 and round(SIP, 4) == 0.0037 and round(SIP / GRAY) == 16
assert abs(SIP * 70 * 4184 - 0.020 * 4184 * 13) < 1e-9              # the heat that the tea gives is the heat that the body takes


def strand(c, x0, x1, y, colour=METAL, size=0.32, per=1.7, broken=()):
    """A long molecule as two waves with steps between them. broken: places where one wave is torn."""
    def f(x, s):
        return y + s * size * math.cos(2 * math.pi * (x - x0) / per)
    for s in (1, -1):
        run = []
        for i in range(int((x1 - x0) / 0.04) + 1):
            x = x0 + 0.04 * i
            if s == 1 and any(abs(x - b) < 0.13 for b in broken):
                if len(run) > 1:
                    c.path(run, color=colour, width=1.6)
                run = []
            else:
                run.append((x, f(x, s)))
        c.path(run, color=colour, width=1.6)
    for i in range(int((x1 - x0) / 0.212) + 1):
        x = x0 + 0.212 * i
        if abs(f(x, 1) - f(x, -1)) > 0.15:
            c.segment((x, f(x, 1)), (x, f(x, -1)), color="light", width=1.0)
    return f


@figure("p10-06-three-views-a-dose", size=(FULL, 2.7), kind="three-views",
        alt="Three views side by side. What you see: a person near a source. The model: a track through a cell with a few broken places. The signs: D equals energy over mass, one gray is one joule in a kilogram.")
def views(c):
    page(c, FULL, 2.7)
    w = 4.2
    xs = (0.3, 4.75, 9.2)
    for x, t in zip(xs, ("what you see", "the model", "the signs")):
        panel(c, x, 0.75, x + w, 6.55, r"\textbf{" + t + "}")
    stone(c, 1.2, 1.5, 0.85)
    rect(c, 0.6, 1.2, 1.85, 1.5, colour=LINE, fill=tint("#8B5E34", 0.7), layer=FILL)
    person(c, 3.4, 1.2, 4.0)
    x = xs[1] + w / 2
    c.circle((x, 3.5), 1.85, color=GREY, width=1.2, fill="#ffffff", layer=FILL)
    c.circle((x + 0.1, 3.45), 0.95, color=GREY, width=1.0, fill=tint("#7C3AED", 0.85), layer=FILL)
    strand(c, x - 0.65, x + 0.85, 3.45, size=0.25, per=1.0, broken=(x + 0.3,))
    c.path([(x - 1.95, 1.9), (x - 0.9, 2.55), (x - 0.4, 3.0), (x + 0.28, 3.7), (x + 0.7, 4.45), (x + 1.75, 5.3)], color=BETA, width=1.3, dash="dashed", layer=MARK)
    for a, b in ((x - 0.9, 2.55), (x + 0.3, 3.72), (x + 0.75, 4.5)):
        cross(c, a, b, 0.12)
    words(c, x, 1.22, "a few breaks", colour="mutedtext")
    y = xs[2] + w / 2
    c.text((y, 4.7), r"$D=\dfrac{\text{energy that stays}}{\text{mass}}$")
    c.text((y, 3.0), r"$1\ \mathrm{Gy}=1\ \mathrm{J/kg}$")
    says(c, 13.35, 0.35, "drawn, not to scale")


@figure("p10-06-energy-over-mass", size=(FULL, 2.6), kind="drawing",
        alt="Two bodies with the same energy, 0.04 joule. The small body has 20 kilograms and gets 2 milligray, the large one has 80 kilograms and gets 0.5 milligray. Each body is shown with the same sixteen marks of energy, close together in the small one and far apart in the large one.")
def mass(c):
    assert abs(0.04 / 20 - 2e-3) < 1e-12 and abs(0.04 / 80 - 5e-4) < 1e-12
    page(c, FULL, 2.6)
    for x, kg, dose, n, s in ((0.3, 20, "2 mGy", 2, 0.72), (7.0, 80, "0.5 mGy", 4, 0.72)):
        panel(c, x, 0.8, x + 6.35, 6.35, r"\textbf{" + f"{kg} kg" + "}")
        side = n * s
        x0, y0 = x + 1.95 - side / 2, 3.3 - side / 2
        for i in range(n):
            for j in range(n):
                rect(c, x0 + i * s, y0 + j * s, x0 + (i + 1) * s, y0 + (j + 1) * s, colour=METAL, width=0.9, fill=tint(METAL, 0.8), layer=FILL)
                m = 16 // (n * n)
                for k in range(m):
                    if m == 1:
                        dot(c, x0 + (i + 0.5) * s, y0 + (j + 0.5) * s, WARM, 0.09)
                    else:
                        dot(c, x0 + (i + 0.26 + 0.48 * (k % 2)) * s, y0 + (j + 0.26 + 0.48 * (k // 2)) * s, WARM, 0.09)
        words(c, x + 4.9, 4.4, "0.04 J in all")
        words(c, x + 4.9, 3.6, f"$0.04/{kg}$")
        words(c, x + 4.9, 2.8, r"\textbf{" + dose + "}")
        words(c, x + 3.2, 1.25, f"{16 // (n * n)} dots in each block" if n == 2 else "1 dot in each block", colour="mutedtext")
    says(c, 13.35, 0.35, "drawn: a block is 5 kg, a dot is 0.0025 J")


@figure("p10-06-warming-that-nobody-feels", size=(FULL, 1.9), kind="graph",
        alt="Two bars for how much a body gets warmer. One gray gives 0.00024 degrees. A sip of tea gives 0.0037 degrees, sixteen times as much. A fever thermometer shows steps of 0.1 degrees, which would be a bar about 27 times as long as the longer one.")
def warming(c):
    assert round(0.1 / SIP) == 27
    page(c, FULL, 1.9)
    x0, s = 3.3, 8.6 / 0.004
    for y, v, t, colour in ((3.5, GRAY, "one gray", GAMMA), (2.35, SIP, "a sip of tea", WARM)):
        rect(c, x0, y - 0.33, x0 + s * v, y + 0.33, colour=colour, width=1.0, fill=tint(colour, 0.5), layer=FILL)
        words(c, x0 - 0.2, y, t, pos="left")
        words(c, x0 + s * v + 0.15, y, f"{v:.2g}" + " °C" if v == SIP else "0.00024 °C", pos="right")
    c.path([(x0, 1.45), (x0 + 8.6 + 0.5, 1.45)], arrow="->", width=1.0)
    c.segment((x0, 1.45), (x0, 4.2), width=1.0)
    for v in (0, 0.001, 0.002, 0.003, 0.004):
        c.segment((x0 + s * v, 1.37), (x0 + s * v, 1.45), width=0.8)
        words(c, x0 + s * v, 1.12, f"{v:g}")
    words(c, x0 + 4.3, 0.6, "warmer by, in °C", colour="mutedtext")
    words(c, 13.35, 4.5, "One step of a fever thermometer: 0.1 °C, 27 times the longer bar.", pos="left", colour="mutedtext")
    says(c, 13.35, 0.2, "computed")


@figure("p10-06-few-breaks-in-the-wrong-place", size=(FULL, 2.75), kind="particles",
        alt="Two panels with many small water molecules and one long twisted molecule. Left, heat: each molecule shakes a little, nothing is broken. Right, a ray: one path crosses the panel with five broken places, and one of them lies on the long molecule. All other molecules are untouched.")
def breaks(c):
    page(c, FULL, 2.75)
    rng = random.Random(6)
    for k, (x, t) in enumerate(((0.3, "heat: a little for all"), (7.0, "a ray: much for a few"))):
        panel(c, x, 1.25, x + 6.35, 6.7, r"\textbf{" + t + "}", colour="#6BA3C7", share=0.92)
        hits = ((x + 0.8, 1.9), (x + 2.0, 2.65), (x + 3.35, 3.62), (x + 4.45, 4.45), (x + 5.5, 5.45))
        strand(c, x + 0.5, x + 5.9, 3.3, broken=(x + 3.35,) if k else ())
        for i in range(12):
            for j in range(9):
                a, b = x + 0.45 + 0.49 * i + rng.uniform(-0.08, 0.08), 1.6 + 0.52 * j + rng.uniform(-0.08, 0.08)
                if abs(b - 3.3) < 0.55 or b > 6.0 or (k and any(math.hypot(a - u, b - v) < 0.3 for u, v in hits)):
                    continue
                c.circle((a, b), 0.075, fill=tint("#6BA3C7", 0.25), color=None, width=0, layer=MAIN)
                if not k:
                    for s in (-1, 1):
                        c.segment((a + 0.13 * s, b - 0.06), (a + 0.13 * s, b + 0.06), color=WARM, width=0.8)
        if k:
            c.path([(x + 0.1, 1.45), *hits, (x + 6.2, 6.2)], color=BETA, width=1.3, dash="dashed", layer=MARK)
            for u, v in hits:
                cross(c, u, v, 0.14)
    words(c, 3.47, 0.82, "nothing is broken", colour="mutedtext")
    words(c, 10.17, 0.82, "five places are broken, one of them in the plan", colour="mutedtext")
    says(c, 13.35, 0.3, "drawn, not to scale")


@figure("p10-06-check-which-unit", size=(FULL, 2.0), kind="drawing",
        alt="A table with five questions and an empty last column for the unit. How many nuclei in this jar decay in each second? How much energy did the seeds get in each kilogram? Which way of working gives the workers less later harm? Which of two salts has more decays in a minute? How much did a beam leave in each gram of a crystal?")
def units(c):
    page(c, FULL, 2.0)
    rows = [("The question", "Unit?")] + [(t, None) for t in ("How many nuclei in this jar decay in each second?", "How much energy did the seeds get in each kilogram?", "Which way of working gives the workers less later harm?",
                                                                "Which of two salts has more decays in a minute?", "How much energy did a beam leave in each gram of a crystal?")]
    grid(c, 0.4, 4.85, (10.2, 2.7), rows, height=0.7)
