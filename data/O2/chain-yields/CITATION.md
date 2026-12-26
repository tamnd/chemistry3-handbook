# Citation

Five accounts of the share of a peptide at the end of its synthesis, from two texts.

- Accounts A to D: A. R. Mitchell, "Bruce Merrifield and solid-phase peptide synthesis: a historical assessment", *Biopolymers* 90 (2008) 175 to 184, https://doi.org/10.1002/bip.20925. The manuscript UCRL-JRNL-237037 is open at https://www.osti.gov/servlets/purl/944322 and was read on 2026-12-24. The book reference is `mitchell2007`.
- Account E: the page "Proteins: The Synthesis of Peptides and Proteins" of the Chemistry Department of Purdue University, https://chemed.chem.purdue.edu/genchem/topicreview/bp/1biochem/proteins4.html, read on 2026-12-24. The book reference is `purduepeptide2026`.

## Files

- `extract/accounts.csv`: one row for each account. `units` is the number of amino acids in the chain, `share_percent` the overall yield as printed, `days` the time where the text gives one. For account A the text gives 11 months.

## Two typings

`extract/` was typed from the two texts. `typed-again/` was typed in a second reading. The same program made both, so this check is weaker than two separate readers. No person has compared the table with the texts yet.

## Uncertainty

- The texts print two digits at most and no uncertainty. They are looks back at the work and not the first reports, which we did not read.
- For E the page says 369 chemical reactions, each step "essentially 99%", and 17 percent for the whole way. These three do not fit together if 99 is taken as exact. It names no source.
- The yields count different things. In a flask the product was cleaned after each step, and on beads only at the end.
