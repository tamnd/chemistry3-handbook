# Citation

`extract/honeys.csv`: K. El Hawari, M. Al Iskandarani, F. Jaber, R. Ezzeddine, L. Ziller, M. Perini, L. Bontempo, M. Pellegrini and F. Camin, *Evaluation of honey authenticity in Lebanon by analysis of carbon stable isotope ratio using elemental analyzer and liquid chromatography coupled to isotope ratio mass spectrometry*, Journal of Mass Spectrometry 56 (2021) e4730, Table 1, <https://doi.org/10.1002/jms.4730>. Open copy: PMC8244054. Book reference `elhawari2021`.

## What it holds

For 33 jars of honey the carbon isotope value of the honey and of its protein in per mil, each with the spread of three measurements, the difference and the share of a second sugar as the paper prints them, and what the authors call the jar. The names of the flowers are those of the paper.

`fetch.py DIR` gets the open copy and looks for the numbers in its text. `fetch.py --check` computes each share again with the value of −9.7 ‰ for the second sugar.

## Uncertainty

- The spread in the table is that of three measurements of one jar. The paper gives a larger uncertainty for the method: 0.2 ‰ for the honey, 0.4 ‰ for the protein and 1.8 percent for the share.
- The jars were not drawn by chance. The counts tell nothing about the honey of a country.
- Jars 4 and 31 have no value for the protein, so no share can be computed.
- In jar 27 the printed difference has another sign than the two values. We keep it as it is printed, and the program reports it.
- In jar 13 the two values give 6.1 percent and the paper prints 7.0. We do not know which of its numbers is wrong. It changes no count.
- Jar 15 has a share of 8.6 percent and passed because of the uncertainty. A second test of the paper, which is not in this table, called it false.
- The test sees only a second sugar with another isotope value than the honey. A jar that passes is not proved to be honest.
