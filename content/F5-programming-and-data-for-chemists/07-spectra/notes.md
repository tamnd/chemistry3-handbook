---
title: Notes
---

## History

::: note {for=history}
Albert Michelson built his instrument with two ways for light in the 1880s, and with Edward Morley he looked for the motion of the Earth in 1887 [@wikipediamichelson2026]. Nobody could then turn a long record into a spectrum in a useful time. The first cheap infrared instruments of the 1950s still had a prism [@wikipediaftir2026]. What was missing was the arithmetic.

It came in 1965 with the paper of James Cooley and John Tukey [@cooley1965]. Others had found the fast way before them, among them Gordon Danielson and Cornelius Lanczos in 1942 for pictures with X-rays, and Gauss in 1805 [@wikipediafastfourier2026]. A year later Janine Connes published spectra of Venus with a resolution of a tenth of a wavenumber [@wikipediaftir2026]. Abraham Savitzky and Marcel Golay gave chemists their weights in 1964 [@savitzky1964], and Jean Steinier, Yves Termonia and Jules Deltour mended the tables in 1972 [@steinier1972]. We did not open the papers of 1964, 1965 and 1972. What we say about them is from encyclopedia articles [@wikipediasavitzky2026].
:::

## For teachers

::: note {for=teachers}
The chapter needs pencils and no computer. Start with the eight numbers on the board, and give each group one of the eight questions. When all eight sums stand side by side, somebody will ask why 5, 6 and 7 repeat the others, and that is @exr:fou-why-a-mirror.

The hardest thought is that the instrument never saw the spectrum. We know of no study on it, so we built the chapter on our own guess about where people get lost. Ask at the end: "Who decided how wide this line is?" The answer has a mirror, a window and a person in it.

Let the learners write down their prediction about the 90 turns before they open @sec:fou-step. @lab:fou-wheel-on-film shows the same thing without numbers. Keep it on paper: flashing light is a danger for some people. Neither lab has been tested by a person yet.

For a short lesson take @sec:fou-multiply-and-add, @sec:fou-step and the paper lab. The recipe with the parabola has critics, and a good paper for a student who wants to read further is open to all [@schmid2022]. It shows that fast noise gets through these weights, and that they are worst at the ends of a curve.
:::

## Where the numbers come from

- *Eight readings.* Computed, two waves with the heights 1 and 0.5, rounded to three decimals.
- *Outputs.* All outputs come from runs of the files in `examples/F5`. A second program with another library computed the transforms and the windows once more, and the results agree.
- *Lines and windows.* The widths and the feet are computed from the formulas of the three windows. A leaflet for users of infrared instruments has 22 percent for the box and almost the same widths [@herres1984].
- *The lamp in @fig:fou-opening.* The places of the gaps are measured [@nistco2vib2026]. The glow of the lamp, the widths and the depths of the gaps are invented.
- *The record of the lab.* Computed from three lines and noise. The program that made it is in the folder of the figures, and the file says "computed" in its first line.
- *Ethanol.* The hum in @fig:fou-problem-ethanol is the computed one of F1, with the places of the groups from a database [@bmse000297].
- *Invented.* All peaks, all scans, the article with the two peaks, the spark, and the wobble of the mains in the problems.

## Where it goes

The width of a line comes back wherever a record ends. In nuclear magnetic resonance the hum fades by itself, and in X-ray work a crystal is only so large. What the lines of an infrared spectrum mean is a matter of A2 and Q3, and the instrument itself is in A9. In this volume, Chapter 8 leaves the peaks and follows many reactions through time. A step that is too long comes back there with other bad effects.

## Talk about it

1. A picture of a smoothed curve looks more trustworthy than the noisy one. Should a journal ask for both?
2. An instrument that does all the choices for you is easy to use. Which of the four choices would you want to see on the screen, and which could stay hidden?
3. Two spectra of one sample differ. In which order do you look for the reason?
