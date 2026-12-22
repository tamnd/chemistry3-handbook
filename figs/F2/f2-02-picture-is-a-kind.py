"""F2, Chapter 2, fig:lbl-picture-is-a-kind. Eight substances against the pictures. The dots are read from the registry of the series."""

from pathlib import Path

import yaml
from _f2_ghs import pictogram
from _f2_label import MARK

from chb.figlib import FULL, figure

COLOURS = "real"

ROOT = Path(__file__).resolve().parents[2]
NAMES = {"ethanol": "ethanol", "sodium-hydroxide": "sodium hydroxide", "propan-2-ol": "propan-2-ol", "acetic-acid": "acetic acid, undiluted",
         "methanol": "methanol", "silver-nitrate": "silver nitrate", "copper-ii-sulfate-pentahydrate": "blue copper sulfate", "sodium-chloride": "table salt"}
CODES = [f"GHS{i:02d}" for i in range(1, 10)]


def registry():
    out = {}
    for f in sorted((ROOT / "substances").glob("*.yaml")):
        for e in yaml.safe_load(f.read_text(encoding="utf-8")):
            if e["id"] in NAMES:
                out[e["id"]] = e["ghs"]
    return out


@figure("f2-02-picture-is-a-kind", size=(FULL, 2.5), kind="graph",
        alt="A table with eight substances and the nine pictures; a dot marks each picture that belongs to the substance. Ethanol has the flame. "
            "Sodium hydroxide has the corrosion sign. Propan-2-ol has the flame and the exclamation mark. Undiluted acetic acid has the flame and the corrosion "
            "sign. Methanol has flame, skull and health hazard. Silver nitrate has flame over circle, corrosion and environment. Blue copper "
            "sulfate has corrosion, exclamation mark and environment. Table salt has none.")
def kind_not_grade(c):
    c.view(0, 13.4, 0.55, 6.95)
    ghs = registry()
    x0, dx, dy, top = 4.6, 1.02, 0.63, 5.4
    for j, code in enumerate(CODES):
        pictogram(c, x0 + j * dx, 6.3, 0.5, code)
    c.segment((0.1, top + 0.3), (13.3, top + 0.3), width=0.8)
    for i, (key, name) in enumerate(NAMES.items()):
        y = top - i * dy
        c.text((0.2, y), name, pos="right", gap=0)
        for j, code in enumerate(CODES):
            has = code in ghs[key].get("pictograms", [])
            c.circle((x0 + j * dx, y), 0.15 if has else 0.04, fill=MARK if has else "light", color=None)
        c.segment((0.1, y - dy / 2), (13.3, y - dy / 2), color="light", width=0.5)
