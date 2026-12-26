---
title: Notes
---

## History

::: note {for=history}
Shot noise and the noise of a warm wire are ten years apart. In 1918 Walter Schottky wrote about currents that change by themselves [@schottky1918]. In 1928 two papers stood one after the other in the same issue of the *Physical Review*. John B. Johnson had measured the trembling of warm conductors [@johnson1928], and Harry Nyquist had computed it from the theory of heat [@nyquist1928]. We have read the summaries of the last two papers and only the title of the first.
:::

::: note {for=history}
Johnson's summary has a number that you can check. For an amplifier that lets a band of 5000 Hz pass, it gives $V^2/R = 0.8\times 10^{-16}$ W. By @eq:noi-warm it is $4\,k_\mathrm{B}\,T\,\Delta f = 4 \times 1.38\times 10^{-23} \times 298 \times 5000 = 0.82\times 10^{-16}$ W. He also turned the formula round. From the noise that he measured he found the constant of Boltzmann, near the value that was accepted then [@johnson1928].
:::

::: note {for=history}
In 1942 Selig Hecht, Simon Shlaer and Maurice Pirenne asked how few photons a person can see. Before them, people had thought that the light of a weak flash is constant and that the person changes. Their summary says the opposite: at the limit it is the light that changes. From the shape of the answers they found that 5 to 8 caught photons are enough to see a flash [@hecht1942]. We read the summary and not the whole paper.
:::

## Our numbers

- **The invented records** were made by a program with fixed seeds, so they look the same each time. The noise of a count comes from the distribution of Poisson, and all other white noise from the bell curve. The slow noise keeps 96 percent of each value for the next one. Real flicker noise has another shape.
- **The dark current** of @fig:noi-dark-cold starts from an invented 900 electrons at 20 °C. At −20 °C we took 27. The rule behind it is that the current of a silicon detector follows half of the gap of silicon, 0.56 eV of 1.12 eV. Many real detectors follow another number, and the data sheet gives it.
- **The band and the time.** "A band of 1 Hz is a look of half a second" holds for an instrument that takes a plain mean over the time $t$: then $\Delta f = 1/(2t)$. Other filters have other factors near this one.
- **The real floor** is the record of the weakest standard in `data/F5/liquid-chromatogram` [@fischer2023], from 12 to 15 minutes: 282 readings. The line falls by 172 counts in a minute. After we took this line away, the readings scatter by 28 counts, and a reading and its neighbour are apart by 16 (as the root of the mean square). We did not ask the authors about it.
- **The smoothing** was computed for a peak with the shape of a bell. The table changes with the shape and the width of the peak.
- **The lab** is a simulation with four invented numbers, and they stand in the text above its table. No person has done the lab.
- **The star** of magnitude 0 is computed from 3640 Jy and a band of 0.16 of its middle [@wikipediamagnitude2026]. That is $3640\times 10^{-26} \times 0.16/(6.63\times 10^{-34}) = 8.8\times 10^{9}$ photons.

## One open question

Where does the slow noise come from? White noise has a simple reason, the grains of light and of electricity. The noise that climbs toward low frequencies has been found in many different things, and our source names no single reason for all of them [@wikipediaflickernoise2026]. So nobody can compute it from a formula for a new detector. It has to be measured.

## Where it goes

Chapter 3 takes the scatter of the blank and asks how small a signal can be before nobody should believe it. In Chapter 4 the shadow of a slit takes the part that the window has in this chapter. A narrow slit gives a sharp line and few photons, and a wide one gives many photons and a flat line. The blank between two samples comes back in Chapter 12, when a laboratory has to trust a whole week of results.

How the counts of a radioactive substance scatter is a matter for nuclear chemistry, and the law is the same. How one takes a record apart into frequencies stands in volume N8 of Mathematics 3.0.

## Talk about it

1. Two friends measure the same water. One of them has a scatter of 0.1 and drinks coffee between the readings. The other one has a scatter of 0.5 and reads a blank each time. Whose result do you want?
2. A seller says: "Our instrument shows no noise at all." What do you ask him?
3. When you compare this summer with the last one, which of the two is signal and which is noise? How many summers would you want?

And one thing to show, with nothing but a coin: let everybody at the table toss a coin sixteen times and count the heads. Write the numbers down side by side. Ask who has a bad coin. Nobody under six is at the table, and the coins are counted afterwards.
