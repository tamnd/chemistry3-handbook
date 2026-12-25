# Citation

Alexander J. Peltekoff, Mathieu N. Tousignant, Victoria E. Hiller, Owen A. Melville and Benoît H. Lessard, "Controlled Synthesis of Poly(pentafluorostyrene-ran-methyl methacrylate) Copolymers by Nitroxide Mediated Polymerization and Their Use as Dielectric Layers in Organic Thin-film Transistors", *Polymers* 2020, 12(6), 1231. doi:[10.3390/polym12061231](https://doi.org/10.3390/polym12061231).

The book reference is `peltekoff2020` in `refs/peltekoff2020.yaml`.

## What was measured

The authors made chains from two monomers, pentafluorostyrene and methyl methacrylate, with a nitroxide in control. For seven mixtures they stopped a run early, at a conversion below one tenth, and found the composition of the chains from the spectra of hydrogen and fluorine. Table 2 gives the two shares.

## Files

| File | What it holds |
| --- | --- |
| `extract/points.csv` | two columns of Table 2 of the paper: the share of pentafluorostyrene in the mixture at the start, and its share in the chains. These are shares of molecules and of units, not of mass. The table of the paper has three more rows, two without a composition of the chains and one with a single monomer; they are left out |

## Two typings

`extract/` was taken from the table in the web page of the paper by a program. `typed-again/` was typed from the text of the page, by a program that reads text. The two are the same in each number. No person has compared the table with the source yet.

## Uncertainty

- The paper gives no uncertainty for a single point. The shares have two decimals.
- The paper gives the reactivity ratios $3.50 \pm 0.70$ for pentafluorostyrene and $0.20 \pm 0.21$ for methyl methacrylate, from a least-squares fit of the copolymer equation to these points. The first number comes back from the points, the second does not. `fetch.py --check` finds 3.60 and 0.81 with the sum of squares 0.0080, and the printed pair gives 0.0888. The curve that the paper draws in its Figure 4 goes through the points and so belongs to a second ratio near 0.8. We do not know where the difference comes from, and we have not asked the authors.
