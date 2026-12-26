"""E2, Chapter 7: limestone, granite, gypsum and rock salt, and the ions that each gives to water."""

from _e2_07 import BLUE, FINE, FULL, GREY, INK, IONS, SOIL, TEX, WATER, figure, mix, np, page, tint, words

H = 2.8
ROCKS = (
    ("limestone", "#E7DFC9", ("Ca", "HCO3"), "much, in months"),
    ("granite", "#D9C2B8", ("Na", "Ca", "HCO3"), "a little, and silica"),
    ("gypsum", "#F3F4F6", ("Ca", "SO4"), "much, in hours"),
    ("rock salt", "#E0F2FE", ("Na", "Cl"), "very much, in seconds"),
)
FORM = [(-1.05, 0.0), (-0.9, 0.75), (-0.35, 1.15), (0.45, 1.05), (1.0, 0.6), (1.1, 0.0)]


@figure("e2-07-four-rocks-four-waters", size=(FULL, H), kind="drawing",
        alt="Four columns. Each has a piece of rock above, an arrow, and a beaker of water below with its ions. Limestone: calcium and hydrogencarbonate, much. Granite: a little sodium, calcium, hydrogencarbonate and silica. Gypsum: calcium and sulfate. Rock salt: sodium and chloride.")
def draw(c):
    page(c, FULL, H)
    rng = np.random.default_rng(4)
    for k, (name, color, ions, said) in enumerate(ROCKS):
        x = 1.75 + 3.33 * k
        words(c, x, 6.75, r"\large " + name)
        c.polygon([(x + a, 4.95 + b) for a, b in FORM], fill=color, color=INK, width=1.3)
        if name == "granite":
            for a, b in rng.uniform((-0.75, 0.12), (0.8, 0.8), (26, 2)):
                c.point((x + a, 4.95 + b), color=INK if a * b > 0 else "#B45309", r=1.1)
        elif name == "limestone":
            for b in (0.35, 0.7):
                c.segment((x - 0.93, 4.95 + b), (x + 0.93, 4.95 + b), color=mix(SOIL, 0.5), width=0.7)
        elif name == "gypsum":
            for a in (-0.6, -0.2, 0.2, 0.6):
                c.segment((x + a - 0.12, 5.05), (x + a + 0.12, 5.85), color=GREY, width=0.7)
        else:
            for a, b in ((-0.6, 0.12), (0.05, 0.3), (-0.35, 0.55)):
                c.polygon([(x + a, 4.95 + b), (x + a + 0.4, 4.95 + b), (x + a + 0.4, 5.33 + b), (x + a, 5.33 + b)], color=GREY, width=0.7)
        c.arrow((x, 4.75), (x, 4.15), color=WATER, width=1.8)
        c.rounded_rect(x - 1.5, 0.95, x + 1.5, 3.95, 0.12, color=WATER, fill=tint(BLUE, 0.72), width=1.0)
        if name == "granite":
            spots = ((-0.75, 3.1, "Na"), (0.7, 3.2, "Ca"), (0.0, 1.95, "HCO3"))
        else:
            spots = [(a, b, ions[(j + i) % 2]) for i, b in enumerate((3.4, 2.45, 1.5)) for j, a in enumerate((-0.95, 0.0, 0.95))]
        for a, b, ion in spots:
            c.circle((x + a, b), 0.46 if ion in ("HCO3", "SO4") else 0.37, color=IONS[ion][1], fill=tint(IONS[ion][1], 0.6), width=1.0)
            words(c, x + a, b, TEX[ion], size=FINE)
        words(c, x, 0.5, said, size=FINE)
