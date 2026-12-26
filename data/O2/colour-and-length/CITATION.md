# Citation

Delia B. Rodriguez-Amaya and Mieko Kimura, *HarvestPlus Handbook for Carotenoid Analysis*, HarvestPlus Technical Monograph 2, IFPRI and CIAT, 2004, https://assets.publishing.service.gov.uk/media/57a08cbae5274a31e00013d4/tech02.pdf. The book reference is `rodriguezamaya2004`. The handbook collects values of Britton (1995) and Davies (1976). We read pages 13 to 16 on 2026-12-23 and not the first papers.

The three dyes for food come from the English Wikipedia: `wikipediatartrazine2026`, `wikipediasunsetyellow2026` and `wikipediaallurared2026`. The number of the version that we read is in the note of each reference.

## Files

- `extract/bands.csv`: the wavelengths at which each molecule takes the most light.
- `extract/bands-from-the-bottom.csv`: the second typing of the peaks.
- `extract/steps.csv`: ours. How far the middle band moves for one more double bond, between neighbours of the first table. `fetch.py --check` works it out again.

| Column | What it holds |
| --- | --- |
| `double_bonds` | the double bonds that follow each other in one row |
| `double_bonds_from` | `source`: the handbook gives the number. `count`: we counted it on the drawing with N=N, and three for each ring of six |
| `bands_nm` | all peaks and shoulders of the source, in nm |
| `middle_or_only_band_nm` | the middle one of three, or the only one |

## Two typings

The peaks were typed two times: in `extract/bands.csv` from the top, and in `extract/bands-from-the-bottom.csv` from the bottom, with only the names and the peaks. `fetch.py --check` compares them. One program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the handbook, so that a person can do it.

## Uncertainty

- The handbook says that an instrument is off by 1 to 2 nm between 400 and 500 nm, and that values of different papers differ by a little.
- The band at 425 nm of β-carotene is a shoulder and no peak.
- The liquids are not the same. The handbook has shifts of 2 to 24 nm for the same molecule in another liquid.
- Sunset yellow is at 480 nm at pH 1. At pH 13 the same source has 443 nm.
- In water many azo dyes of this kind have the H on a nitrogen atom. Then the count of double bonds is another one.
