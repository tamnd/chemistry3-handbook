# Citation

M. M. Alghamdi and G. T. Russell, "On the Activation Energy of Termination in Radical Polymerization, as Studied at Low Conversion", *Polymers* 2024, 16 (22), 3225. <https://doi.org/10.3390/polym16223225>, read at <https://www.mdpi.com/2073-4360/16/22/3225> on 2026-12-25. The reference of the book is `alghamdi2024`.

## Files

| File | Source | What it holds |
| --- | --- | --- |
| `extract/runs.csv` | Table 1 | 47 runs: monomer, initiator, temperature in °C, the constant of the speed in 1/s, the mean constant of the end in L/(mol s), the mean length |
| `extract/energies.csv` | Tables 2, 3 and 4 | activation energies in kJ/mol and the factors in front of them |

MMA is methyl methacrylate, BMA butyl methacrylate, DMA dodecyl methacrylate, ST styrene. The rows for the constant of two radicals with one unit each (`k_t 1,1` in Table 2) are left out.

## Measured or computed

Only `k_o_per_s` in `runs.csv` and the rows `dp_p_measured` in `energies.csv` are measurements of the authors. `k_t_l_per_mol_s` is computed from `k_o_per_s` with the constants of Table 2, and `dp_n_computed` is computed from both with the Mayo equation. `fetch.py --check` does this again and finds each value of the 42 runs with AIBN within 5 percent or within the rounding of the length. The constants of Table 2 come from other papers, which the authors name.

The share of the deaths that hand over a hydrogen atom is 0.63 for the three methacrylates (measured for the first one, assumed for the two others) and 0.1 for styrene.

## Two typings

`extract/` was taken by a program out of the text of the page. `typed-again/` was typed column by column by an AI agent. No person has compared the tables with the page yet.

## Uncertainty

The authors give a plus and minus for the energies of Tables 3 and 4, and it stands in the column `plus_minus`. Table 1 has no uncertainty. At 85 °C seven runs of one monomer lie between 2.03 and 3.81 in units of 0.0001 per second, and this shows the scatter.

## The substances

The books use the numbers only, on paper. How the runs were done stands in the paper and not in the book.

## The checksum of the page

`polymers-16-03225.html` in `SHA256SUMS` is the page as it was read on 2026-12-25. The publisher counts visits on it, so a later copy has other bytes. Compare the tables, and not the checksum.
