"""P10, Chapter 9, the tables: four demands on a mark, five marks to judge, three quick sentences, five experiments, four stable marks."""

from _p10_fol import BAD, FULL, GREEN, GREY, figure, grid, marks, page

LIFE = {r["mark"]: r for r in marks.table()}
UNIT = {"s": "seconds", "min": "minutes", "h": "hours", "d": "days", "y": "years"}


def life(mark, digits=0):
    """The half-life in round words."""
    return f"{round(float(LIFE[mark]['half_life']), digits):,.{digits}f} {UNIT[LIFE[mark]['unit']]}"


@figure("p10-09-four-demands", size=(FULL, 2.9), aspect="auto", kind="drawing", alt=f"A table of the four questions for a mark. Same element and form: lead-212 ions pass for lead ions and fail for a piece of lead metal. Half-life: for a leaf over a week, carbon-14 with {life('C-14')} passes, carbon-11 with {life('C-11')} fails. Seen from outside: sodium-24 with gamma rays passes, carbon-14 fails. Little enough: few atoms pass, so many decays that cells stop dividing fail.")
def four_demands(c):
    """P10, Chapter 9, fig:fol-four-demands."""
    page(c, FULL, 2.9)
    rows = [
        (("Same element,", "in the same form?"), ("lead-212 ions", "for the ions of lead"), ("lead-212 ions", "for a piece of lead metal")),
        (("Does the half-life", "fit?"), (f"carbon-14, {life('C-14')},", "for a leaf over a week"), (f"carbon-11, {life('C-11')},", "for a leaf over a week")),
        (("Can it be seen from", "where you stand?"), ("sodium-24, gamma rays,", "from outside a tank"), ("carbon-14, slow electrons,", "from outside a tank")),
        (("Is it little enough?",), ("a trace of phosphorus-32", "in a plant"), ("so much of it that the cells", "stop dividing")),
    ]
    colors = {(k, 1): GREEN for k in range(4)} | {(k, 2): BAD for k in range(4)}
    grid(c, (0.2, 4.1, 8.6), 6.95, ("The question", "Passes", "Fails"), rows, 1.5, first=1.15, colors=colors)


@figure("p10-09-check-does-it-fit", size=(FULL, 2.6), aspect="auto", kind="drawing", alt=f"A table with five questions and a proposed mark for each. Water rises in a tree, over hours: oxygen-15, {life('O-15')}. Carbon dioxide in a growth room, the mark must be gone by evening: carbon-14, {life('C-14')}. Iron in a leaf, over a week: phosphorus-32, {life('P-32')}. Flow in a closed steel pipe, heard from outside: tritium, {life('H-3')}. Phosphate in a seedling, over ten days: phosphorus-32, {life('P-32')}.")
def fit(c):
    """P10, Chapter 9, fig:fol-check-fit."""
    page(c, FULL, 2.6)
    rows = [
        ("How fast does water rise in a tree, over hours?", "oxygen-15", life("O-15")),
        (("Which plant takes up most carbon dioxide?", "The mark must be gone by evening."), "carbon-14", life("C-14")),
        ("Where does iron go in a leaf, over a week?", "phosphorus-32", life("P-32")),
        ("How fast is the flow in a steel pipe, from outside?", "tritium", life("H-3")),
        ("Where does phosphate go in a seedling, over ten days?", "phosphorus-32", life("P-32")),
    ]
    grid(c, (0.2, 8.55, 11.1), 6.2, ("Question", "Mark", "Half-life"), rows, 1.15, first=1.0)


@figure("p10-09-check-what-else-could-it-be", size=(FULL, 2.15), aspect="auto", kind="drawing", alt="A table with three results and three quick sentences. The mark in a bone rises from day to day: the bone has grown. Sugar with heavy hydrogen is given, an hour later the heavy hydrogen is in the body water: the sugar has turned into water. Substance Z gets the mark later than all others: Z is the last one of the chain.")
def what_else(c):
    """P10, Chapter 9, fig:fol-check-else."""
    page(c, FULL, 2.15)
    rows = [
        (("1. The mark in a bone rises", "from day to day."), "``The bone has grown.''"),
        (("2. Sugar with heavy hydrogen is given. An hour", "later the heavy hydrogen is in the body water."), ("``The sugar has turned", "into water, and fast.''")),
        (("3. Substance \\textit{Z} gets the mark later", "than all others."), ("``\\textit{Z} is the last one", "of the chain.''")),
    ]
    grid(c, (0.2, 8.6), 5.05, ("The result", "The quick sentence"), rows, 1.4, first=1.12)


@figure("p10-09-check-neutral-mark", size=(FULL, 2.6), aspect="auto", kind="drawing", alt="A table with five experiments. Ethanol with deuterium at the bond that breaks: how fast does it react? A plant with heavy water only: how does it grow? Cells with a large amount of phosphorus-32: how fast do they divide? A seedling with a trace of phosphorus-32: where does the phosphate go? A field with nitrogen-15 in its nitrate: where does the nitrogen go?")
def neutral(c):
    """P10, Chapter 9, fig:fol-check-neutral."""
    page(c, FULL, 2.6)
    rows = [
        ("ethanol", "deuterium at the bond that breaks", "How fast does it react?"),
        ("a plant", "heavy water and no other water", "How fast does it grow?"),
        ("dividing cells", "a large amount of phosphorus-32", "How fast do they divide?"),
        ("a seedling", "a trace of phosphorus-32", "Where does phosphate go?"),
        ("a field", "nitrogen-15 in the nitrate", "Where does nitrogen go?"),
    ]
    grid(c, (0.2, 3.0, 8.9), 6.2, ("What", "Mark", "Question"), rows, 1.05, first=0.95)


@figure("p10-09-marks-without-clicks", size=(FULL, 2.3), aspect="auto", kind="drawing", alt="A table of four stable marks with their share in nature and a job. Carbon-13, 1.07 percent, the breath after a drink. Nitrogen-15, 0.364 percent, fertilizer in a field. Deuterium, 0.0115 percent, the water of a body. Oxygen-18, 0.205 percent, where the oxygen from a leaf comes from.")
def silent(c):
    """P10, Chapter 9, fig:fol-marks-without-clicks."""
    page(c, FULL, 2.3)
    rows = [
        ("carbon-13", "1.07 percent", "mass or NMR", "the breath after a drink"),
        ("nitrogen-15", "0.364 percent", "mass or NMR", "fertilizer in a field"),
        ("deuterium", "0.0115 percent", "mass or NMR", "the water of a body"),
        ("oxygen-18", "0.205 percent", "mass", "the oxygen from a leaf"),
    ]
    grid(c, (0.2, 3.0, 6.1, 9.2), 5.4, ("Mark", "Share in nature", "Seen by", "A job"), rows, 1.05, first=0.95, colors={(k, 1): GREY for k in range(4)})
