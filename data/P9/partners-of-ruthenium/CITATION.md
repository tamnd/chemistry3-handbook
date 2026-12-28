# Citation

C. R. Bock, J. A. Connor, A. R. Gutierrez, T. J. Meyer, D. G. Whitten, B. P. Sullivan and J. K. Nagle, "Estimation of excited-state redox potentials by electron-transfer quenching", *Journal of the American Chemical Society* 1979, 101, 4815 to 4824, https://doi.org/10.1021/ja00511a007. The book reference is `bock1979`. A copy on the web page of Bowdoin College was read on 2026-12-28.

## What it is

The complex [Ru(bpy)3]2+ was excited with light in acetonitrile. The authors measured how quickly aromatic nitro compounds take its excited state away, and compared the rate constants with the potential of each partner. From this comparison they estimated the potential of the excited complex.

## Files

| File | What it holds |
| --- | --- |
| `extract/potentials.csv` | the four potentials of the complex in acetonitrile |
| `extract/eight-partners.csv` | eight of the partners: potential and rate constant |

The paper has more partners than these. `fetch.py` holds the numbers a second time and goes round the square. Both typings are by one program, and no person has compared them with the paper yet.

## Uncertainty

- The authors give each potential of the complex with a doubt of 0.07 V.
- The partner with -1.15 V is nitrobenzene. Its rate constant is so small that other losses can hide behind it.
