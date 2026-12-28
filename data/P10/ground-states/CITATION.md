# Citation

International Atomic Energy Agency, Nuclear Data Section, *Live Chart of Nuclides*, data service, <https://www-nds.iaea.org/relnsd/vcharthtml/api_v0_guide.html>. The table of all ground states, read on 2026-12-28. The service made this table on 2023-10-18. Asked for single nuclides on 2026-12-28, it gives newer half-lives for thorium-230 (75,584 years), thorium-234 (24.157 days) and radon-222 (3.8222 days): see `data/P10/nuclides`. In the references of the book it is `iaealivechart2026`.

## Files

| File | What it holds |
| --- | --- |
| `extract/ground-states.csv` | 3386 nuclides: protons, neutrons, symbol, half-life with its uncertainty and unit, half-life in seconds, the first two ways of decay with their shares in percent, the share in the natural element, the charge radius in fm, the year of discovery. The text of each cell is that of the service. |

The ways of decay have the short names of the service: A alpha, B- beta, EC+B+ capture of an electron or a positron, SF splitting, P a proton, N a neutron, IT a gamma ray from an excited state. The word STABLE stands for "no change was seen". Three rows have no proton: the neutron, and groups of 4 and 6 neutrons.

## Uncertainty

- The column `unc` has the uncertainty of the half-life in its last digits. For most nuclides near the stable ones it is below a few percent. Far from them it can be half of the value.
- For some nuclides the half-life is a width in keV or MeV. The column in seconds has then the converted value.
- Half-lives that are only limits count as measured in our counts. The sign for a limit is not in this extract.
- The word STABLE depends on the judgement of the evaluators. Another list counts 251 nuclides where this one has 244.
