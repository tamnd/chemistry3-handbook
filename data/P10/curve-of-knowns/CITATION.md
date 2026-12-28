# Citation

- W. F. Libby, "Radiocarbon dating", Nobel Lecture, 12 December 1960, Figure 3, "Curve of Knowns", page 601. <https://www.nobelprize.org/uploads/2018/06/libby-lecture.pdf>, loaded on 28 December 2026.

## What it holds

`extract/knowns.csv` has one row for each point of the figure: the name of the sample, the laboratory, the age that historians or a count of rings gave, the share of radiocarbon compared with living matter, and half the length of the upright arrow of the point.

## Uncertainty

- The points were read by an AI agent from the page at 300 dots per inch, with the lines of the graph as the ruler, and a second time from a smaller picture. Both readings agree within 0.002 in the share. An age is read to about 20 years.
- The lecture says on page 603 that the errors are the standard deviations of the counting only. The arrows are taken so.
- The lecture does not say from which year the known ages count. The chapter counts them from 1950. For the redwood, cut in 1874, this can make the age about 75 years too small.
- The known ages have a doubt of their own, which `knowns.csv` does not hold: 200 years for the tombs of Hemaka and Zet, and 50 years for Tayinat.
- The measurements are from about 1950 to 1960. Later laboratories measured better.
