# Citation

E. D. Hughes, C. K. Ingold, S. Masterman, "Reaction kinetics and the Walden inversion. Part I. Homogeneous hydrolysis and alcoholysis of β-n-octyl halides", *Journal of the Chemical Society* 1937, 1196 to 1201, doi 10.1039/jr9370001196, and E. D. Hughes, C. K. Ingold, A. D. Scott, "Part II. Homogeneous hydrolysis, alcoholysis, and ammonolysis of α-phenylethyl halides", 1937, 1201 to 1208, doi 10.1039/jr9370001201. The book references are `hughes1937octyl` and `hughes1937phenyl`. The numbers come from the scan of the journal at the Internet Archive, read on 2026-12-23.

## Files

- `extract/octyl.csv`: Table II of Part I, page 1200, the 2-bromooctane and 2-chlorooctane rows. The rotations are specific rotations in yellow light at 20 °C. `kept_percent` is the share of the optical purity that is left, and a minus sign says that the product has the other hand. "Calculated" rows are the authors' values for an exchange that goes only by SN2.
- `extract/phenylethyl.csv`: Table I of Part II, page 1205, the chloride rows with water, propanone, methanol and ethanol. The angles are those of the pure liquids in a tube of 10 cm. The optical purity stands once for two experiments in the paper, and both rows have it here. "low" and "high" are the words of the paper.

## Two typings

`extract/` was typed from the page images. `typed-again/` was typed in a second reading of the same images. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the tables with the pages yet. `fetch.py` gets the images, so that a person can do it.

## Uncertainty

- The paper gives no error for the shares. Two experiments of one kind (1a and 1b) gave corrected angles of -9.3° and -6.1°, so the shares have an uncertainty of some percent.
- `kept_corrected_percent` allows for bromide that racemised before the exchange. The correction is the authors' own.
