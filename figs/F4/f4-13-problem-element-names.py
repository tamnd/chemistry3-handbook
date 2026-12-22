"""F4, Chapter 13, fig:wor-problem-origins. Twenty elements with the word behind the name, after wikipediaelementnames2026."""

from _f4_world import COUNT, ORIGIN, STRUT, page, tint

from chb.figlib import FULL, figure

CARDS = (("Ne", "neon", "new"), ("Ga", "gallium", "Gaul"), ("Gd", "gadolinium", "J. Gadolin"), ("He", "helium", "the Sun"), ("Rb", "rubidium", "deep red"),
         ("U", "uranium", "Uranus"), ("Ho", "holmium", "Stockholm"), ("Br", "bromine", "stench"), ("Hf", "hafnium", "Copenhagen"), ("Cm", "curium", "the Curies"),
         ("Ar", "argon", "lazy"), ("Se", "selenium", "the Moon"), ("Ge", "germanium", "Germany"), ("Cs", "caesium", "sky blue"), ("Pd", "palladium", "Pallas"),
         ("Es", "einsteinium", "A. Einstein"), ("Re", "rhenium", "the Rhine"), ("I", "iodine", "violet"), ("Ti", "titanium", "the Titans"), ("Po", "polonium", "Poland"))
assert [sum(s in ORIGIN[g] for s, _, _ in CARDS) for g in ("place", "god or sky", "property", "person")] == [6, 5, 6, 3]


@figure("f4-13-problem-element-names", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Twenty cards: " + "; ".join(f"{s}, {n}, {w}" for s, n, w in CARDS) + ".")
def problem_element_names(c):
    page(c, FULL, 2.6)
    w, h = 2.55, 1.52
    for i, (symbol, name, source) in enumerate(CARDS):
        x, y = 0.1 + (w + 0.12) * (i % 5), 4.95 - 1.62 * (i // 5)
        c.rounded_rect(x, y, x + w, y + h, 0.1, width=0.8, fill="white", color="muted")
        c.text((x + 0.45, y + 1.12), STRUT + rf"\textbf{{{symbol}}}", color=COUNT)
        c.text((x + 0.85, y + 1.12), STRUT + name, pos="right", gap=0, size="footnotesize")
        c.rounded_rect(x + 0.1, y + 0.12, x + w - 0.1, y + 0.72, 0.08, fill=tint(COUNT, 0.9), color=None)
        c.text((x + w / 2, y + 0.42), STRUT + source)
