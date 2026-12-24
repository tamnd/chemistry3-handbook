# Citation

What two pairs of a DNA double helix give when they lie on each other, for the ten kinds of steps. B1, Chapter 12, adds up short helices with it.

Two pages of the English Wikipedia, read on 2026-12-24:

- [Nucleic acid thermodynamics](https://en.wikipedia.org/wiki/Nucleic_acid_thermodynamics), the table of the nearest neighbours for 1 mol/L of sodium chloride. The page names J. SantaLucia, *Proc. Natl. Acad. Sci. USA* 95, 1460 (1998). The book references are `wikipedianucthermo2026` and `santalucia1998`.
- [Nucleic acid double helix](https://en.wikipedia.org/wiki/Nucleic_acid_double_helix), the table of the stacking of the steps, and the table of the melting of the steps on the first page. The page names E. Protozanova, P. Yakovchuk and M. D. Frank-Kamenetskii, *J. Mol. Biol.* 342, 775 (2004). The book reference is `wikipediadnahelix2026`.

We did not read the papers.

## Files

- `extract/steps.csv`: one row for each of the ten steps, and two rows for the ends of a helix. A step is written from 5′ to 3′; the second column has the same step on the other chain, from 5′ to 3′ too. Then come the enthalpy, the entropy and the Gibbs energy at 37 °C from the first table. The last two columns are the Gibbs energy of stacking and that of the whole step from the two other tables, in kcal/mol as printed. A row of an end has no value there.
- `fetch.py` checks the table. With a folder it reads the two pages again and looks for all values.

## Uncertainty

- The first table has rounded numbers, which are the fit to many melting curves. For CGTTGA the page gives −22.4 kJ/mol by the sum and −21.8 kJ/mol by a measurement. The sum of the kJ values in the table is −22.7, because the page added values in kcal/mol. So a sum is not surer than about half a kilojoule per mole.
- The two sets of numbers were measured in different ways and at different amounts of salt. So the last column is smaller than the column of the Gibbs energy. Only numbers of one set may be compared.
- The numbers hold for DNA in water with much salt, near pH 7.
- The pages change. The sums in `SHA256SUMS` belong to the pages as they were on 2026-12-24.
