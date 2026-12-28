# Citation

Nine records of the Crystallography Open Database, <https://www.crystallography.net/cod/>, taken on 2026-12-28. The address of a record is `https://www.crystallography.net/cod/NUMBER.cif`.

| Record | Solid | Layers in the cell | Paper that the record names | Book reference |
| --- | --- | --- | --- | --- |
| 2310812 | zinc sulfide | 16 | S. Mardix, E. Alexander, O. Brafman and I. T. Steinberger, Acta Crystallographica 22 (1967) 808 to 812 | `cod2310812` |
| 2310815 | zinc sulfide | 20 | the same paper | `cod2310815` |
| 2310813 | zinc sulfide | 48 | the same paper | `cod2310813` |
| 2310814 | zinc sulfide | 60 | the same paper | `cod2310814` |
| 8103827 | cadmium iodide | 12 | V. K. Agrawal, G. C. Trigunayat and G. K. Chadha, Zeitschrift für Kristallographie 134 (1971) 161 to 165 | `cod8103827` |
| 2106203 | cadmium iodide | 14 | L. Gulzari, G. K. Chadha and G. C. Trigunayat, Acta Crystallographica B 27 (1971) 2293 to 2298 | `cod2106203` |
| 2106204 | cadmium iodide | 16 | the same paper | `cod2106204` |
| 2106205 | cadmium iodide | 20 | the same paper | `cod2106205` |
| 2106999 | cadmium iodide | 30 | R. K. Jain, G. K. Chadha and G. C. Trigunayat, Acta Crystallographica B 26 (1970) 1785 to 1791 | `cod2106999` |

The papers were not opened for this folder. We read the records.

## What the files hold

- `extract/records.csv`: for each record the solid, the symbol, the edges a and c in picometres, and the number of close-packed layers in the cell.
- `extract/layers.csv`: one line for each layer, from the bottom of the cell to the top. `height` is a part of the edge c. `letter` is A for atoms at (0, 0), B for (1/3, 2/3) and C for (2/3, 1/3).

In zinc sulfide we took the layers of sulfur, and in cadmium iodide those of iodine. The metal atoms lie between these layers and are left out.

## Uncertainty

- The records give no uncertainty for the cells. The authors knew the height of one layer and multiplied it by the number of layers, so the straight line through the heights is not a test of nature. It is a test of our counting.
- The letters are a model that the authors fitted to the strengths of the spots. Our program copies this model and does not judge it.
- The height of a layer is the same everywhere in a record. In a real crystal the layers next to a change may lie a little closer or farther.
