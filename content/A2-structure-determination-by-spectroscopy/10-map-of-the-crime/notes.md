---
title: Notes
---

## History

::: note {for=history}
In September 1971 Jean Jeener gave a lecture at a summer school in Basko Polje in Yugoslavia. He proposed to give a sample two pushes, to look at the answer, and to compute a spectrum with two axes from it [@wikipediajeener2026]. Later people called this map COSY.
:::

::: note {for=history}
Five years later Walter Aue, Enrico Bartholdi and Richard Ernst published such spectra with two dimensions and showed how to use them [@aue1976]. We have read the summary of the paper. The road from there to the maps of this chapter was short: HMBC came ten years after it [@bax1986].
:::

## Where it is used today

The records of this chapter come from a collection for people who study the small molecules of living things. When somebody finds an unknown signal in a plant extract, the maps of known substances are a place to compare [@bmrb2026]. In a mixture a map helps twice, because two substances that lie on each other in one axis are often apart in the other one.

## Where it goes

Chapter 11 takes a jar without a label, and there a fourth map says who is near in space. Chapter 13 looks at structures that were published with a thread too much. In Chapter 14 the maps lie in some of the files, and you choose whether you need them. How a pair of pushes makes a second axis is the matter of volume P15.

## Read on

The raw files of both substances are free to read, and `fetch.py` in the data set `bmrb-maps` shows how to open them with a short program. If you like to look for hidden things, take the strip at 1.28 ppm and write your own rule that tells a false spot from a true one. The entry on two-dimensional spectra in Wikipedia has a longer list of maps than this chapter [@wikipediatwodnmr2026].

## Talk about it

1. A machine makes the three maps overnight, and a program proposes a structure from them in a second. What would you ask the program before you believe it?
2. In the map of linalool two spots go over five bonds, and we cannot explain why they are so tall. Should a report name them, if the structure is not in doubt?

## Credits of the records {#sec:crs-credits}

*Linalool.* Record bmse001138 of the BMRB, 100 mM in CDCl₃, Bruker Avance III, 500 MHz. Depositors: Maria Nesterova, Lawrence Clos, Christopher Stancic, Mark Anderson and John Markley, 17 February 2016, <https://doi.org/10.13018/BMSE001138>.

*Vanillin.* Record bmse000597 of the BMRB, saturated in DMSO, Bruker DMX, 500 MHz. Depositors: Francisca Jofre, Mark Anderson and John Markley, 4 March 2009, <https://doi.org/10.13018/BMSE000597>. In its COSY file the axis down is stretched: the signals at 3.84, 6.96 and 9.77 ppm stand at 3.41, 7.70 and 11.56 ppm, so one ppm has become 1.374 ppm. We took the stretch out by hand and read one thing from this file, the pair 7.42 with 6.96. Its two spots have 3356 and 2091 times the noise.

The page on the data policy says that the data are free of charge, and it names no licence for single records. Both were taken on 23 December 2026. We divided the heights by the noise, forgot their sign, left out all points near the noise, and drew lines of equal height. For the COSY map we kept from each pair of places on both sides of the diagonal the smaller height. For the HMBC and COSY maps of linalool the records have no list of spots, and for vanillin the list has two of them. We read the others ourselves, and nobody else has checked our reading. The tables are in the data set `bmrb-maps`.
