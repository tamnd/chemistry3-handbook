# Constants

This folder holds the constants of nature, in a few small files. `chb` reads all of them as one registry, so a key is in one file only.

| File | What it holds |
| --- | --- |
| `si.yaml` | the constants that define the SI |
| `exact.yaml` | the exact values that follow from them, as R and F |
| `measured.yaml` | the measured constants, each with its uncertainty |
| `adopted.yaml` | the values that people agreed on, as the standard pressure |

The text never types a constant by hand. It writes `\const{R}`, and `chb` prints the value, the unit and the uncertainty that the level of the volume asks for. A number typed by hand that is the value of a constant is a fault of `chb check` (U008).

An entry looks like this. The key is the name that `\const{}` takes, with ASCII letters, digits and `_`.

```yaml
m_e:
  symbol: 'm_\mathrm{e}'
  name: electron mass
  value: "9.1093837139e-31"
  uncertainty: "0.0000000028e-31"
  unit: kg
  source: CODATA
  version: "2022"
```

| Field | Meaning |
| --- | --- |
| `symbol` | the symbol in math |
| `name` | the name of the constant, as in the source |
| `value` | the value as a string; `...` marks an exact value with more digits, as `"1.054571817...e-34"` |
| `uncertainty` | the standard uncertainty as a string in the same form, or `exact` |
| `unit` | the SI unit in the form of `\qty{}{}`, as `J mol^-1 K^-1`; 1 for a pure number |
| `source` | SI (the SI Brochure), CODATA or IUPAC |
| `version` | the version of the source, as `"2022"` for CODATA 2022 |
| `digits` | optional: the significant digits that `\const{key}` prints at every level, as 3 for g |
| `note` | optional: a note on the value, as for g, which is a rounded value and not a measured one |

The values of CODATA have the digits of Table XXXIII in the paper of the task group on the 2022 adjustment (https://arxiv.org/abs/2409.03787, CC BY 4.0). They are typed from the paper and not copied from the site of NIST. Every entry that is in this table was compared with it, digit for digit. The table has no $g_\mathrm{n}$: its value was adopted by the CGPM in 1901. A new adjustment changes the values here, in one pull request, with a change note.

To add a constant, copy an entry, keep the digits of the source, and give the source and the version.

The rules are in [docs/content-format.md](../docs/content-format.md), section 6, and in [docs/plan/44-numbers-and-data.md](../docs/plan/44-numbers-and-data.md).
