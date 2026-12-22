# Citation

R. Consden, A. H. Gordon, A. J. P. Martin, "Qualitative analysis of proteins: a partition chromatographic method using paper", *Biochemical Journal* 38, 224 to 232, 1944, doi 10.1042/bj0380224. The book reference is `consden1944`. The numbers come from the scan of the journal at the Internet Archive, https://archive.org/details/sim_biochemical-journal_1944_38_3, read on 2026-12-23.

## Files

- `extract/rf.csv`: eight of the fifteen columns of Table 2, page 228, for all 23 amino acids. Each number is the way of the band divided by the way of the front of the liquid, on Whatman no. 1 paper at room temperature.
- `extract/formulas.csv`: the molecular formula of each amino acid. The paper does not give them; we wrote them down, and the molar masses of the book are computed from them.

| Column | Liquid | "Addition" in the paper |
| --- | --- | --- |
| `phenol_hcn` | phenol | HCN |
| `phenol_nh3_3` | phenol | 3% ammonia |
| `phenol_nh3_01` | phenol | 0.1% ammonia |
| `phenol_coal_gas` | phenol | coal gas |
| `phenol_cupron` | phenol | cupron |
| `collidine` | collidine | none |
| `butanol_cupron` | n-butanol | cupron |
| `butanol_nh3_3` | n-butanol | 3% ammonia |

The percentage is the strength of the ammonia solution in the tray of the chamber. An empty cell is a dash in the paper.

## Two typings

`extract/rf.csv` was typed from the page image. `typed-again/rf.csv` was typed later, from a turned and larger image of the same page. The two are the same in each cell. The same program made both, and it had seen the first typing, so this check is weaker than two separate readers. No person has compared the table with the page yet. `fetch.py` gets the image, so that a person can do it.

## Uncertainty

- The paper prints two decimals and gives no uncertainty for the values of this table.
- Four of the values with cupron in phenol (norleucine, isoleucine, phenylalanine, proline) and that of methionine were measured with the spot put on after the liquid had already run some distance. The two cystine values of 0.13 belong to a product of its decomposition, as the paper says in a note.
