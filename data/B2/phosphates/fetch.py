"""Check the twelve phosphates and the sums that the chapter makes with them.

    python -I fetch.py --check    without the network
    python -I fetch.py FOLDER     the same, and get the page with the table into FOLDER

The numbers were typed from the page, so this program does not write them.
"""

import csv
import math
import sys
import urllib.request
from pathlib import Path

here = Path(__file__).parent
first, second = ((here / part / "phosphates.csv").read_text(encoding="utf-8") for part in ("extract", "typed-again"))
assert first == second, "the two typings differ"
fall = {r["phosphate"]: float(r["standard_kJ_per_mol"]) for r in csv.DictReader(first.splitlines())}
assert len(fall) == 12
assert list(fall.values()) == sorted(fall.values()), "the list is not in order"
RT = 0.008314 * 298.15
for name, step, constant in (("phosphoenolpyruvate", -31.4, 3.2e5), ("1,3-bisphosphoglycerate", -18.9, 2.0e3),
                             ("phosphocreatine", -12.6, 161), ("glucose 1-phosphate", 9.6, 0.021),
                             ("glucose 6-phosphate", 16.7, 1.2e-3), ("glycerol 3-phosphate", 21.3, 1.9e-4)):
    here_step = fall[name] - fall["ATP"]
    assert abs(here_step - step) < 0.05, name
    assert abs(math.exp(-here_step / RT) / constant - 1) < 0.05, (name, math.exp(-here_step / RT))
print("12 phosphates, all checks passed")
if len(sys.argv) > 1 and sys.argv[1] != "--check":
    request = urllib.request.Request("https://pmc.ncbi.nlm.nih.gov/articles/PMC12843986/", headers={"User-Agent": "textbook-check/1.0"})
    (Path(sys.argv[1]) / "PMC12843986.html").write_bytes(urllib.request.urlopen(request, timeout=60).read())
