# Citation

Felix Rummel, Patrick B. Warren, David J. Bray, Zeynep Sumer, Jonathan Booth, Ardita Shkurti and Richard L. Anderson, *PhDat*, figshare, 2025, <https://doi.org/10.6084/m9.figshare.29071202>, read on 2026-12-28. The book reference is `phdat2025`. The paper to the data is <https://doi.org/10.1038/s41597-025-06306-9>, `rummel2025`.

The numbers come from three records of the file `PhDat.json`:

| Our name | Record | Soap | Where its map was printed first |
| --- | ---: | --- | --- |
| `SDS` | 99 | sodium dodecyl sulfate, one tail | R. G. Laughlin, The Aqueous Phase Behaviour of Surfactants, 1994, figure 5.4 |
| `CTAB` | 138 | hexadecyltrimethylammonium bromide, one tail | E. F. Marques and B. F. B. Silva, Surfactants, Phase Behavior, 2013, figure 6b |
| `DDAB` | 140 | didodecyldimethylammonium bromide, two tails | the same, figure 8b |

We did not see the printed maps.

## What it holds

`extract/maps.csv` says which state a mixture of the soap and water is in. One row is one piece of a line at one temperature.

| Column | Meaning |
| --- | --- |
| `soap` | `SDS`, `CTAB` or `DDAB` |
| `temperature_C` | the temperature in °C, each second degree |
| `from_wt_percent`, `to_wt_percent` | the first and the last whole percent of soap, by mass, with this state |
| `state` | the state with the largest probability in the source, with the names of the source |

The names: `L1` is a clear liquid with balls or short rods, `H1` rods in a honeycomb, `I1` a cubic state, `V1` a cubic state in which soap and water both go through, `La`, `La1` and `La2` sheets in a stack, `R1`, `T1` and `M1` narrow states between rods and sheets, `X1` to `X4` solid crystals with more or less water, `U` not known. Two names with a plus stand side by side in one glass.

## Uncertainty

- The source measured nothing. It read the lines of printed maps with a program, on a grid of 1 °C and 1 percent. At a line it gives each neighbour a probability. We keep only the largest one, so a border can be wrong by 1 percent or 1 °C from this step alone.
- The three records say "not found" for the purity of the soap and for the way of measuring.
- For SDS at 26 and 28 °C, from 43 to 89 percent, the source has a thin band `U`: the state there is not known.
- The percent are whole numbers. What happens in a very thin mixture, for example the first balls at 0.2 percent of SDS, does not show.
