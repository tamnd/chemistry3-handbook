---
title: Three Wrong Ideas about Calibration
---

Volume F3 has four wrong ideas about lines, and one of them is that a good $r^2$ makes a line (F3, @mis:fit-good-r-means-line). In an analysis this idea costs you milligrams, so you find it here once more, with a price. The other two are about the instrument and about nothing.

::: misconception mis:cal-r-is-a-mark (The number at the bottom is a mark for the line)
Somebody shows you a calibration with $r^2 = 0.996$ and says: "Better than 0.99, so the line is good." What do you ask for?

In @fig:cal-error-r2 you see this line. In the middle the points lie above it, and at both ends they lie below. The glass with 5 mg/L is read back as 5.16. That is 3 percent too much, and perhaps nobody minds. The glass with 1 mg/L comes back as 0.78, and that is 22 percent too little. One number stands at the bottom of the page for both of them.

A mark in school says how good something is. This number says how much more the signal climbs than it scatters, and a curve climbs too. It would be even closer to 1 if you made the range wider, and the arch would grow with it. So ask for the residuals (@sec:cal-shape-and-cause), and ask what the lowest glass comes back as.
:::

::: figure fig:cal-error-r2 {fig=a1-11-error-r2-is-a-mark width=1}
A bent set with $r^2 = 0.996$. Left, the line. Right, each glass is read back on the line of the left side, and the error is given in percent of what is really in it. Constructed.
:::

::: misconception mis:cal-instrument-knows (A good instrument needs no calibration)
A new instrument costs as much as a car, and its display says "4.60 mg/L". It gives milligrams all by itself. What is left to calibrate?

In Valencia three teachers talked with 77 students of chemistry and chemical engineering about their work with instruments [@domenech2010]. Many saw the instrument as a black box that is exact by itself. Calibration, cleaning and parts that grow old mostly did not come up. The students also expected straight lines between two quantities, and other shapes were often left out.

But where does the display have its milligrams from? Somebody has put standards into this instrument, and it has kept the slope. It has not kept the date. The lamp has grown older since then, and your soup is not the water of the factory. A display with milligrams on it hides the calibration, and so you must look for it. Give the instrument a glass that you know, every day, before it may tell you about one that you do not know (@sec:cal-order).
:::

::: misconception mis:cal-not-found-is-zero (Not found means that nothing is there)
A report says "lead: not found". Your neighbour is glad: "So there is none in it." Is that so?

Ask how well they have looked. A person who looks for a needle from the window of a train finds none either. The words "not found" belong to the method, and "none" would belong to the water. Between the two lies everything under the detection limit. At half the limit a method with the factor three finds the substance in 7 of 100 readings, and in the other 93 it says nothing.

We found no study that counts how many people read a report this way. The cure is one number. "Below 0.08 mg/L" cannot be read as zero (@sec:cal-report).
:::

All three have the same root. A number on a display looks like a property of the sample. It is an answer of a method, and the method has a line, a day and a limit.
