# The roadmap file

`roadmap.yaml` at the root of the handbook is the catalogue of all volumes of Chemistry 3.0: their codes, titles, levels, budgets, prerequisites in Chemistry 3.0, Math 3.0 and Physics 3.0, and the sections of Chemical Abstracts that they cover. The toolchain reads it to check the prerequisites of each `volume.yaml` and the budgets, and the website will read it to show the map of the shelves.

## Where it comes from

The roadmap has two sources in `docs/plan/roadmap/`, and they must agree:

- The master catalogue: the `DATA` block of `tools/catalogue.py`, one line for each volume (code, title, level, year or grades, pages, prerequisites, Math 3.0 prerequisites, Physics 3.0 prerequisites, sections of Chemical Abstracts).
- The shelf files (`S-school.md`, `F-foundations.md`, and so on, one for each shelf). Each volume in a shelf file is a level-3 heading with the code and the title, then one YAML block, then the plan of the volume in prose. The block adds the slug, the status and the state.

`tools/roadmap_export.py` reads the shelf files, checks them against the catalogue, and writes `roadmap.yaml`. It also writes the `volumes` and `slugs` of `content/series.yaml`, in the same order, and keeps the title, the author and the licence of that file. A volume whose shelf file has no block yet is exported from its line of the catalogue, with the status `planned`, and the script names it. Do not edit `roadmap.yaml` or the volumes of `content/series.yaml` by hand. Change the catalogue and the shelf file, then export again:

```sh
uv run --with pyyaml python tools/roadmap_export.py export
```

Then check that the file is current and the graph is sound:

```sh
uv run --with pyyaml python tools/roadmap_export.py check
```

Both commands read `docs/plan/roadmap/` by default; give another folder as an argument. `check` fails on these faults:

- a block with a missing field, an unknown level or status, a section of Chemical Abstracts that does not exist, or a bad slug, state, Math 3.0 code or Physics 3.0 code;
- a code given twice, a code, shelf or title that differs from its heading, or a block in the wrong shelf file;
- a block that differs from the catalogue in its title, slug, level, year, grades, pages, prerequisites, sister prerequisites or sections of Chemical Abstracts;
- a prerequisite that does not exist or that has a higher level (or, inside the undergraduate level, a later year);
- a cycle;
- a graduate or research volume past `planned` without `state: YYYY-MM`;
- a `roadmap.yaml` or a `content/series.yaml` that differs from the export.

The other checks of the plan run from `docs/plan/roadmap/`:

```sh
python3 tools/catalogue.py check      # codes, levels, cycles, redundant prerequisites, codes of the sister projects
python3 tools/catalogue.py coverage   # each section of Chemical Abstracts has a graduate and a research volume
python3 tools/check_shelves.py        # the blocks, and the parts of each plan in prose
python3 tools/regen.py --check        # the generated tables of the plan are current
```

`catalogue.py check` reads the codes of the sister projects from the `roadmap.yaml` files that the variables `MATH3_ROADMAP` and `PHYSICS3_ROADMAP` name. Without the variables it looks for checkouts of math3-handbook and physics3-handbook in `~/github/tamnd/`. `scripts/ci.sh` fetches the Math 3.0 file at the commit that `EDITION` pins (`math3_commit`). It does not fetch a Physics 3.0 file yet.

`chb roadmap check` in tamnd/chemistry3-agent does the same checks in one command on `docs/plan/roadmap/`. `chb roadmap regen` writes the generated tables, and `chb roadmap print` with `yaml`, `table`, `order`, `paths`, `graph`, `phases`, `coverage` or `volumes` prints one of them. `--plan DIR` names another folder. `chb` does not write `roadmap.yaml`: `tools/roadmap_export.py` does.

A change to the map is one pull request that changes the catalogue, the shelf file, the generated tables and `roadmap.yaml` together.

## The fields

The file has three keys: `shelves` (the letter and the name of each shelf, in shelf order), `levels` (the six levels, in order) and `volumes` (one entry for each volume, in shelf order and then by number).

| Field | Meaning |
| --- | --- |
| `code` | The letter of the shelf and a number, as `P2`. A code never changes after the first release of its volume |
| `title` | The plain name of the subject, as "General Chemistry: Reactions and Energy" |
| `slug` | The name of the volume folder after the code: `content/P2-general-chemistry-reactions-and-energy/` |
| `shelf` | The letter of the shelf: S, F, P, Q, A, I, O, B, M, E, T or X |
| `level` | One of `elementary`, `middle`, `high`, `undergraduate`, `graduate`, `research` |
| `year` | Undergraduate volumes only: the usual year of study, 1 to 4 |
| `grades` | School volumes only: the school years that the volume covers, 1 to 12 |
| `budget` | The page budget of the volume. `chb check` warns at 10 percent over and fails at 25 percent over |
| `prerequisites` | The codes of the direct chemistry prerequisites. The volume assumes these and the volumes that they need, and nothing else |
| `math3` | The codes of the direct Math 3.0 prerequisites, as `N1`. A shelf file writes them as `math3:N1` |
| `phys3` | The codes of the direct Physics 3.0 prerequisites, as `T1`. A shelf file writes them as `physics3:T1` |
| `cas` | The sections of Chemical Abstracts that the volume covers, as numbers from 1 to 80. Volumes from the first university year on have them; school volumes have an empty list |
| `status` | One of `planned`, `writing`, `review`, `released`, `redirect`, `withdrawn`. Every volume is `planned` today |
| `state` | Graduate and research volumes: the month (`YYYY-MM`) when the survey of the literature was closed |

The shelf files say `pages` and `prereqs`, and the export writes `budget` and `prerequisites`, the names that `volume.yaml` uses ([content-format.md](content-format.md), section 2).

An example, with prerequisites in the three projects:

```yaml
  - code: P3
    title: Chemical Thermodynamics
    slug: chemical-thermodynamics
    shelf: P
    level: undergraduate
    prerequisites: [P2, F1]
    math3: [N2]
    phys3: [T1]
    cas: [68, 69]
```

The entry in the file also has `year`, `budget` and `status`.

### The sister projects

Math 3.0 is the mathematics and Physics 3.0 is the physics (D5). A volume names the volumes that it needs there and does not teach them again. It recalls the result that it uses in one paragraph.

A bare code can mean three things: P2 is a volume here and another volume in a sister project. So a code of a sister project always has its prefix in text: `physics3:T1`, `math3:N4`. In text that mixes the projects a chemistry code has one too: `chemistry3:P4`. Only the fields `math3` and `phys3` of `roadmap.yaml` and `volume.yaml` leave the prefix out, because the name of the field gives it.

### The sections of Chemical Abstracts

Chemical Abstracts sorts the literature of chemistry into 80 sections. The roadmap uses them as a map with no gaps: each section has at least one graduate volume and one research volume. There is one written exception. Section 50 has no research volume ([plan/52-hazard-policy.md](plan/52-hazard-policy.md)).

## The numbers

The roadmap has 248 volumes and 99,628 pages of budget.

| Level | Volumes | Pages | Pages of one volume |
| --- | --- | --- | --- |
| elementary | 6 | 870 | 120 to 200 |
| middle | 6 | 1,390 | 200 to 280 |
| high | 13 | 4,220 | 250 to 400 |
| undergraduate | 48 | 20,828 | 300 to 500, F1 has 756 and F3 has 698 |
| graduate | 85 | 36,320 | 320 to 550 |
| research | 90 | 36,000 | 300 to 500 |
| total | 248 | 99,628 | |

The order of the levels is a rule: a prerequisite of a volume has a level at most the level of the volume. The plan of the map, its rules for growth and its reading paths are in [plan/roadmap/README.md](plan/roadmap/README.md), and the levels are in [plan/roadmap/levels.md](plan/roadmap/levels.md).
