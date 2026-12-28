# Citation

J. L. Palandri and Y. K. Kharaka, *A Compilation of Rate Parameters of Water-Mineral Interaction Kinetics for Application to Geochemical Modeling*, U.S. Geological Survey Open-File Report 2004-1068 (2004), <https://pubs.usgs.gov/of/2004/1068/>. The book reference is `palandri2004`.

The volume of a mole is from R. A. Robie and B. S. Hemingway, U.S. Geological Survey Bulletin 2131 (1995), <https://pubs.usgs.gov/bul/2131/report.pdf>, `robie1995`.

## What it holds

`extract/minerals.csv` has thirteen rows. The rate far from a full solution is $k = 10^{A}\,a_{\mathrm{H}^+}^{\,n} + 10^{B}$ in mol/(m² s) at 25 °C, with `log_acid` as $A$ and `log_neutral` as $B$. Each part has its activation energy in kJ/mol. The rows are Tables 4, 13, 15, 23, 28, 29 and 33 of the report, read on the pages.

The report gives two sets for quartz, and we keep both: `quartz-fast` and `quartz-slow` are the ends of a range.

## Uncertainty

- The report fits measurements of many authors. For one mineral they often differ by ten times, and the report gives no number for the doubt of a fit.
- The rates hold for clean grains that are stirred in much water. The report says that real rates in nature are expected to be much slower.
- The volumes of labradorite, andesine and oligoclase are drawn as a straight line between albite, 100.07 cm³, and anorthite, 100.79 cm³. The volume of biotite is a round middle between phlogopite, 149.65, and annite, 154.30. For potassium feldspar we took microcline.
