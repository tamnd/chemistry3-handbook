"""M3, Preface, fig:m3-one-part-four-corners. One tube of an aluminium alloy and its four corners."""

from _m3_00 import FULL, METAL, PULL, figure, page, words
from _m3_01 import corners
from _propmap import SOLID, pole, rod

H = 2.75
WIDE, MASS, STRESS = rod("Al", wall=0.1)                 # 100 N in the middle, 0.5 m between the supports, 10 mm of sag
assert (round(WIDE, 1), round(MASS), round(STRESS)) == (12.3, 30, 201), (WIDE, MASS, STRESS)
E, RHO, YIELD = SOLID["Al"]["E"], SOLID["Al"]["rho"], SOLID["Al"]["strength"]
assert (E, RHO, YIELD) == (68.3, 2.71, 248)
LINES = {"process": (r"cooled fast, then kept warm",), "structure": ("tiny guests of magnesium", "and silicon in each grain"),
         "property": (f"stiff {E} GPa, {RHO} g/cm³", f"gives way at {YIELD:.0f} MPa"), "performance": (f"a tube of {MASS:.0f} g",)}


@figure("m3-00-one-part-four-corners", size=(FULL, H), aspect="auto", kind="map",
        alt="A tent pole on two supports in the middle, with a load of 100 newtons that bends it by 10 millimetres. Around it stand four cards that are joined by lines. Below, process: cooled fast, then kept warm. "
            f"Left, structure: tiny guests of magnesium and silicon in each grain. Right, property: 68.3 GPa, 2.71 g/cm³, gives way at 248 MPa. Above, performance: a tube of {MASS:.0f} grams.")
def draw(c):
    page(c, FULL, H)
    corners(c, 6.67, 3.5, 4.35, 2.6, LINES, w=4.5, h=1.5)
    pole(c, 5.1, 8.2, 3.35, sag=0.22, thick=0.16, ink=METAL, push=0.6)
    words(c, 6.05, 2.62, "100 N", colour=PULL)
    words(c, 7.33, 2.62, "10 mm", colour=PULL)
