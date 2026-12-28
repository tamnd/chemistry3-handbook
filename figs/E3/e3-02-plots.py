"""E3, Chapter 2: the graphs. Honey and its neighbours from FoodData Central, firmness from the study of Alpers and others, and the model curves of _e3_02_model."""

from _e3_02 import (
    FINE,
    FULL,
    GREY,
    INK,
    INVENTED,
    MEASURED,
    PROTEIN,
    STRUT,
    SUGAR,
    UP,
    WATER,
    Plot,
    figure,
    figures,
    foods,
    head,
    np,
    page,
    rect,
    table,
    tint,
    words,
)
from _e3_02_model import GRID, opened, rate, seeds, walk

FRUCTOSE, GLUCOSE, SUCROSE, OTHER, REST = SUGAR, "#D97706", "#7C3A06", "#A8A29E", "#57534E"
COLD, HOT = "#0369A1", "#B91C1C"


def parts(name):
    """The parts of 100 g of a food: fructose, glucose, sucrose, other sugars, water, the rest."""
    row = foods()[name]
    v = {k: float(row[f"{k}_g"] or 0) for k in ("fructose", "glucose", "sucrose", "maltose", "galactose", "water")}
    out = [v["fructose"], v["glucose"], v["sucrose"], v["maltose"] + v["galactose"], v["water"]]
    return [*out, 100 - sum(out)]


@figure("e3-02-what-is-in-honey", size=(FULL, 1.55), kind="graph",
        alt="One bar for 100 grams of honey. Fructose has 40.9 grams, glucose 35.8, water 17.1, other sugars 5.4 and the rest 0.8.")
def honey(c):
    page(c, FULL, 1.55)
    f, g, s, o, w, r = parts("honey")
    x, k = 0.6, 0.122
    for said, v, ink in (("fructose", f, FRUCTOSE), ("glucose", g, GLUCOSE), ("other sugars", o + s, OTHER), ("water", w, WATER), ("rest", r, REST)):
        rect(c, x, 1.75, x + k * v, 2.95, tint(ink, 0.45), ink, 1.0)
        m = x + k * v / 2
        if v > 10:
            words(c, m, 2.35, f"{v:.1f} g")
            words(c, m, 3.35, said, color=ink)
        else:
            q = m - 0.1 if v > 2 else m + 0.05
            c.segment((m, 1.7), (q, 1.3), color=GREY, width=0.7)
            words(c, q, 1.05, f"{said}", color=INK)
            words(c, q, 0.5, f"{v:.1f} g")
        x += k * v
    words(c, 0.6, 0.75, "100 g of honey", "right", GREY)


def paste(t):
    """The way of the test in the machine: the temperature and the thickness at the times t in minutes. A model, the thickness has no unit."""
    warm = np.interp(t, (0, 1, 4.72, 7.22, 11.03, 12.6), (50, 50, 95, 95, 50, 50))
    whole, out, dt = 1.0, [], t[1] - t[0]
    for k, now in enumerate(warm):
        if now > 86 and t[k] > 3:
            whole -= 0.75 * whole * dt
        a = float(opened(now if t[k] < 5 else 95, 78, 3.0))
        cool = (95 - now) / 45 if t[k] > 6 else 0.0
        out.append(a * (whole + (1 - whole) * 0.38 * (1 + 1.55 * cool)))
    return warm, np.array(out)


@figure("e3-02-thickness-while-it-heats", size=(FULL, 3.3), kind="graph",
        alt="Two graphs above each other with the same time axis from 0 to 12 minutes. Above, the temperature goes from 50 to 95 degrees, stays, and falls back to 50. Below, the thickness stays near zero, "
            "rises steeply near 80 degrees, has a peak, falls while the paste is hot, and rises again as it cools.")
def thick(c):
    page(c, FULL, 3.3)
    t = np.linspace(0, 12.6, 1261)
    warm, v = paste(t)
    a = Plot(c, (1.35, 6.05, 13.1, 7.55), (0, 12.6), (40, 100))
    a.axes((), (50, 95), "", "temperature (°C)")
    a.points(t, warm, HOT, 1.8)
    b = Plot(c, (1.35, 1.0, 13.1, 5.1), (0, 12.6), (0, 1.15))
    b.axes((0, 2, 4, 6, 8, 10, 12), (), "time (minutes)", "thickness of the paste")
    b.points(t, v, SUGAR, 2.2)
    top = int(v[:600].argmax())
    for u, letter, dy in ((1.9, "A", 0.12), (t[top], "B", 0.12), (6.0, "C", 0.13), (9.6, "D", 0.13)):
        y = float(np.interp(u, t, v))
        b.dots([u], [y], 2.6, SUGAR)
        q = b.at(u + (0.18 if letter == "C" else -0.18 if letter == "D" else 0), y + dy)
        c.circle(q, 0.23, fill="white", color=SUGAR, width=1.0)
        c.text(q, letter, color=SUGAR)
    c.text((13.0, 2.3), STRUT + "A few grains swell. B grains fill the room.", pos="left", gap=0, size=FINE)
    c.text((13.0, 1.8), STRUT + "C grains break. D chains meet again.", pos="left", gap=0, size=FINE)


@figure("e3-02-check-read-the-paste", size=(FULL, 2.4), kind="graph",
        alt="Thickness against temperature from 50 to 95 degrees for two starches. Curve P starts to rise near 62 degrees and has a high peak at 75, then falls. Curve Q starts to rise near 76 degrees and ends lower at 95.")
def check(c):
    page(c, FULL, 2.4)
    p = Plot(c, (1.0, 1.05, 12.6, 5.3), (50, 95), (0, 1.1))
    p.axes((50, 60, 70, 80, 90), (), "temperature (°C)", "thickness")
    t = np.linspace(50, 95, 400)
    a = opened(t, 67.5, 2.0) * (0.42 + 0.58 / (1 + np.exp((t - 81) / 3.2)))
    b = 0.5 * opened(t, 82, 2.0)
    p.points(t, a, SUGAR, 2.2)
    p.points(t, b, UP, 2.2, "dashed")
    p.text(70.5, 1.03, "P", SUGAR, "center")
    p.text(92, 0.6, "Q", UP)


@figure("e3-02-problem-two-dishes", size=(FULL, 2.5), kind="graph",
        alt="The part of the grains that have swollen, in percent, against the temperature from 50 to 85 degrees. Curve K passes 50 percent at 57 degrees and curve L at 69 degrees.")
def dishes(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.35, 1.05, 12.6, 5.5), (45, 85), (0, 104))
    p.axes((45, 50, 55, 60, 65, 70, 75, 80, 85), (0, 25, 50, 75, 100), "temperature (°C)", r"swollen grains (\%)", grid=True)
    t = np.linspace(45, 85, 400)
    p.points(t, 100 * opened(t, 57, 1.5), SUGAR, 2.2)
    p.points(t, 100 * opened(t, 69, 1.8), UP, 2.2, "dashed")
    p.text(55.0, 72, "K", SUGAR)
    p.text(67.0, 72, "L", UP)


@figure("e3-02-same-weight-harder", size=(FULL, 2.5), kind="graph",
        alt="Two pairs of bars for wheat bread in a closed plastic bag in the fridge, fresh and after ten days. Left, the water in 100 grams of bread: 45.4 grams, then 42.3. "
            "Right, the firmness: 100 percent, then 424 percent.")
def same(c):
    page(c, FULL, 2.5)
    for x, said, vals, top, unit in ((0.9, "water in 100 g", (45.4, 42.3), 50, " g"), (7.6, "firmness, fresh = 100", (100, 424), 440, "")):
        words(c, x + 2.4, 5.95, said)
        c.segment((x - 0.1, 1.2), (x + 4.9, 1.2), color=INK, width=0.8)
        for k, (v, day) in enumerate(zip(vals, ("fresh", "after 10 days"), strict=True)):
            h = 3.8 * v / top
            ink = WATER if x < 2 else PROTEIN
            rect(c, x + 0.35 + 2.4 * k, 1.2, x + 1.95 + 2.4 * k, 1.2 + h, tint(ink, 0.65 if k == 0 else 0.35), ink, 1.0)
            words(c, x + 1.15 + 2.4 * k, 1.2 + h + 0.3, f"{v:g}{unit}")
            words(c, x + 1.15 + 2.4 * k, 0.75, day)


@figure("e3-02-seed-and-walk", size=(FULL, 3.2), kind="graph",
        alt="Three curves against temperature from minus 20 to 65 degrees. A blue dashed curve, how easily a seed forms, falls from 1 at minus 5 to zero at 60. A red dashed curve, how easily the chains move, rises from zero at minus 5. "
            "A thick ochre curve, the product of both, has its top at 4 degrees. The freezer lies where the product is zero, the fridge at the top, the room at about one third.")
def seed_walk(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.2, 1.05, 12.9, 6.4), (-20, 65), (0, 1.12))
    p.axes((-20, -10, 0, 10, 20, 30, 40, 50, 60), (0, 0.5, 1), "temperature (°C)", "", fy="{:g}")
    warm = GRID[::20]
    x = np.concatenate(([-20.0], warm, [65.0]))
    p.points(x, np.concatenate(([1.0], seeds(warm), [0.0])), COLD, 1.4, "dashed")
    p.points(x, np.concatenate(([0.0], walk(warm), [walk([65.0])[0]])), HOT, 1.4, "dashed")
    y = np.concatenate(([0.0], rate(warm), [0.0]))
    p.points(x, y, SUGAR, 2.6)
    for a, said in ((-18, "freezer"), (4, "fridge"), (21, "room")):
        p.upright(a, 0, 1.12, GREY, 0.7)
        v = float(rate([a])[0]) if a > -5 else 0.0
        p.dots([a], [v], 2.8, SUGAR)
        words(c, p.u(a), 6.75, f"{said}, {figures(a)} °C", size=FINE)
    p.text(-11.6, 0.93, "a seed forms", COLD, size=FINE)
    p.text(46, 0.99, "the chains move", HOT)
    p.text(27.5, 0.37, "both together: the bread goes stale", SUGAR, "right")


@figure("e3-02-amylose-and-amylopectin-melt", size=(FULL, 1.6), kind="graph",
        alt="A line of temperature from 0 to 180 degrees. An ochre band from 50 to 60 degrees has the name amylopectin, and a brown band near 150 degrees the name amylose. A mark at 100 degrees says water boils.")
def melt(c):
    page(c, FULL, 1.6)
    x0, x1 = 0.7, 12.9
    at = lambda t: x0 + (x1 - x0) * t / 180                                            # noqa: E731
    c.arrow((x0, 1.35), (x1 + 0.35, 1.35), color=INK, width=1.0)
    for t in range(0, 181, 20):
        c.segment((at(t), 1.35), (at(t), 1.24), color=INK, width=0.7)
        c.text((at(t), 0.98), r"\strut " + f"{t}", size=FINE, tick=True)
    words(c, 6.8, 0.45, "temperature (°C)")
    rect(c, at(50), 1.37, at(60), 2.6, tint(SUGAR, 0.35), SUGAR, 1.0)
    words(c, at(55), 3.35, "amylopectin")
    words(c, at(55), 2.88, "crystals of returned starch melt", color=GREY)
    rect(c, at(146), 1.37, at(154), 2.6, tint(SUCROSE, 0.35), SUCROSE, 1.0)
    words(c, at(150), 3.35, "amylose")
    words(c, at(150), 2.88, "stays in bread that is warmed", color=GREY)
    c.segment((at(100), 1.35), (at(100), 2.1), color=WATER, width=1.4, dash="dashed")
    words(c, at(100), 2.35, "water boils", color=WATER)


@figure("e3-02-three-sweeteners", size=(FULL, 2.75), kind="graph",
        alt="Three squares of one hundred small fields, one field for each gram in 100 grams. White sugar is all sucrose. Brown sugar has 95 fields of sucrose, 1 of glucose, 1 of fructose, 1 of water and 2 of the rest. "
            "Honey has 41 of fructose, 36 of glucose, 1 of sucrose, 4 of other sugars, 17 of water and 1 of the rest.")
def three(c):
    page(c, FULL, 2.75)
    inks = {"fructose": FRUCTOSE, "glucose": GLUCOSE, "sucrose": SUCROSE, "other sugars": OTHER, "water": WATER, "the rest": REST}
    pale = {"fructose": 0.15, "glucose": 0.6, "sucrose": 0.15, "other sugars": 0.3, "water": 0.45, "the rest": 0.0}
    for j, (name, title) in enumerate((("white sugar", "white sugar"), ("brown sugar", "brown sugar"), ("honey", "honey"))):
        f, g, s, o, w, r = parts(name)
        v = dict(zip(("sucrose", "glucose", "fructose", "other sugars", "water", "the rest"), (s, g, f, o, w, r), strict=True))
        n = {k: int(a) for k, a in v.items()}
        for k in sorted(v, key=lambda k: v[k] - n[k], reverse=True)[:100 - sum(n.values())]:
            n[k] += 1
        print(name, {k: round(a, 2) for k, a in v.items()}, n)
        x0, y0, u = 0.55 + 4.35 * j, 1.55, 0.365
        words(c, x0 + 5 * u, y0 + 10 * u + 0.4, title)
        row = [k for k in v for _ in range(n[k])]
        for i, k in enumerate(row):
            a, b = x0 + u * (i % 10), y0 + u * (i // 10)
            rect(c, a + 0.02, b + 0.02, a + u - 0.02, b + u - 0.02, tint(inks[k], pale[k]))
    for k, (x, y) in zip(inks, ((4.9, 1.05), (8.4, 1.05), (0.75, 1.05), (4.9, 0.5), (0.75, 0.5), (8.4, 0.5)), strict=True):
        rect(c, x, y - 0.13, x + 0.27, y + 0.14, tint(inks[k], pale[k]))
        words(c, x + 0.42, y, k, "right")


@figure("e3-02-error-honey-is-no-sugar", size=(FULL, 2.0), kind="graph",
        alt="Three bars: the grams of sugar in one level tablespoon. White sugar 12.6 grams, brown sugar pressed down 13.4 grams, honey 17.2 grams.")
def error_honey(c):
    page(c, FULL, 2.0)
    rows = []
    for name, mass in (("white sugar", 3 * 4.2), ("brown sugar", 3 * 4.6), ("honey", 21.0)):
        f, g, s, o, *_ = parts(name)
        rows.append((name, mass, mass * (f + g + s + o) / 100))
    print(rows)
    x0, k = 3.0, 0.42
    for j, (name, mass, sweet) in enumerate(rows):
        y = 3.75 - 1.15 * j
        words(c, x0 - 0.2, y + 0.18, name, "left")
        words(c, x0 - 0.2, y - 0.25, f"spoon of {mass:.1f} g", "left", GREY, size=FINE)
        rect(c, x0, y - 0.38, x0 + k * mass, y + 0.38, "white", GREY, 0.9, dash="dashed")
        rect(c, x0, y - 0.38, x0 + k * sweet, y + 0.38, tint(SUGAR, 0.4), SUGAR, 1.0)
        words(c, x0 + k * sweet / 2, y, f"{sweet:.1f} g of sugars")
    words(c, x0, 0.5, "one level tablespoon of each", "right", GREY)


@figure("e3-02-error-stale-is-dry", size=(FULL, 2.7), kind="graph",
        alt="How fast wheat bread gets firm against the water it lost in ten days, for four places. A grey dashed line shows the idea that drier means firmer. "
            "The bag in the fridge lost least, 3.1 points, and is far above the line at 0.41. The bag in the room lost 3.5 points and has 0.29.")
def error_dry(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.35, 1.05, 12.9, 5.95), (0, 12), (0, 0.6))
    p.axes((0, 2, 4, 6, 8, 10, 12), (0, 0.2, 0.4, 0.6), "water lost in ten days (g for each 100 g of bread)", "firmer by (N each day)")
    p.points([0, 11.8], [0.0, 0.585], GREY, 1.4, "dashed")
    p.text(6.6, 0.42, "the idea “stale is dry”", GREY, "center")
    rows = {(r["place"], r["wrapping"]): (float(r["moisture_loss_percent"]), float(r["firming_N_per_day"])) for r in table("staling", "storage.csv") if r["bread"] == "wheat"}
    for (place, wrap), (x, y) in rows.items():
        cold = place == "fridge"
        p.dots([x], [y], 3.0, COLD if cold else MEASURED)
        said = {"paper bag with fine holes": "room, paper bag", "bread box": "room, bread box", "plastic bag": "fridge, closed bag" if cold else "room, closed bag"}[wrap]
        dx, dy, pos = {"fridge, closed bag": (0.0, 0.06, "center"), "room, closed bag": (-0.8, -0.055, "center"), "room, bread box": (0.0, -0.06, "center"), "room, paper bag": (0.75, -0.06, "center")}[said]
        p.text(x + dx, y + dy, said, COLD if cold else INK, pos)


@figure("e3-02-data-four-places", size=(FULL, 2.9), kind="graph",
        alt="Two groups of four bars, the firming rate in newton per day. Wheat bread: paper bag 0.51, bread box 0.27, plastic bag 0.29, plastic bag in the fridge 0.41. "
            "Sourdough bread: 1.30, 1.27, 0.92 and 1.38. Each bar has a line for one standard deviation.")
def places(c):
    page(c, FULL, 2.9)
    rows = table("staling", "storage.csv")
    for j, (bread, title, top, ticks) in enumerate((("wheat", "wheat bread", 0.7, (0, 0.2, 0.4, 0.6)), ("sourdough", "sourdough bread", 1.8, (0, 0.5, 1.0, 1.5)))):
        x0 = 1.0 + 6.75 * j
        p = Plot(c, (x0, 1.45, x0 + 5.45, 5.9), (0, 4), (0, top))
        p.axes((), ticks, "", "firmer by (N each day)")
        head(c, x0 + 2.7, 6.95, title)
        for k, r in enumerate(r for r in rows if r["bread"] == bread):
            y, s = float(r["firming_N_per_day"]), float(r["firming_sd"])
            ink = COLD if r["place"] == "fridge" else GREY
            rect(c, p.u(k + 0.2), p.v(0), p.u(k + 0.8), p.v(y), tint(ink, 0.55), ink, 1.0)
            c.segment((p.u(k + 0.5), p.v(y - s)), (p.u(k + 0.5), p.v(y + s)), color=INK, width=1.0)
            for e in (y - s, y + s):
                c.segment((p.u(k + 0.42), p.v(e)), (p.u(k + 0.58), p.v(e)), color=INK, width=1.0)
            a, b = {0: ("paper", "room"), 1: ("box", "room"), 2: ("bag", "room"), 3: ("bag", "fridge")}[k]
            words(c, p.u(k + 0.5), 1.1, a, size=FINE)
            words(c, p.u(k + 0.5), 0.65, b, size=FINE, color=ink)


@figure("e3-02-problem-rice", size=(FULL, 2.5), kind="graph",
        alt="Firmness of cooked rice against hours in the fridge, two rows of open rings, invented. Rice M starts at 2 and rises fast to 9 within 24 hours. Rice N starts at 1 and rises slowly to 3.")
def rice(c):
    page(c, FULL, 2.5)
    p = Plot(c, (1.2, 1.05, 12.6, 5.5), (0, 25), (0, 10))
    p.axes((0, 4, 8, 12, 16, 20, 24), (0, 2, 4, 6, 8, 10), "time in the fridge (hours)", "firmness (N), invented")
    h = np.array([0, 1, 2, 4, 8, 12, 24])
    p.dots(h, [2.0, 4.1, 5.3, 6.5, 7.5, 8.2, 9.0], 2.6, INVENTED, True)
    p.dots(h, [1.0, 1.1, 1.2, 1.4, 1.8, 2.2, 3.1], 2.6, SUGAR, True)
    p.text(20, 9.3, "rice M", INVENTED)
    p.text(20, 3.5, "rice N", SUGAR)


@figure("e3-02-problem-lorry", size=(FULL, 3.2), kind="graph",
        alt="Two graphs above each other against the hours of one night, from 0 to 14. Above, the temperature of the loaf falls from 24 to 3 degrees by hour 6, stays until hour 10, and rises to 20. "
            "Below, the firmness as open rings, invented: it rises slowly at first, fastest from hour 5 to 10, and slowly at the end.")
def lorry(c):
    page(c, FULL, 3.2)
    t = np.linspace(0, 14, 1401)
    warm = np.interp(t, (0, 1, 6, 10, 13, 14), (24, 24, 3, 3, 20, 20))
    a = Plot(c, (1.35, 5.35, 12.9, 7.3), (0, 14.4), (0, 26))
    a.axes((), (0, 10, 20), "", "loaf (°C)")
    a.points(t, warm, HOT, 1.8)
    firm = 1.0 + 0.16 * np.concatenate(([0.0], np.cumsum(0.5 * (rate(warm)[1:] + rate(warm)[:-1]) * np.diff(t))))
    b = Plot(c, (1.35, 1.05, 12.9, 4.4), (0, 14.4), (0.8, 2.6))
    b.axes(range(0, 15, 2), (1, 1.5, 2, 2.5), "time (hours)", "firmness (N), invented")
    h = np.arange(0, 15)
    v = np.interp(h, t, firm)
    print([round(float(x), 2) for x in v])
    b.dots(h, v, 2.6, INVENTED, True)

