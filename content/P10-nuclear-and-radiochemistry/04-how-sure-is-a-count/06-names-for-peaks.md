---
title: Names for peaks
---

A click has no name. It sounds the same for caesium and for potassium. With a crystal in place of a tube, the click gets a size, and with the size comes the name.

## Sort the rays {#sec:sur-sort-rays}

Many nuclei are left with too much energy after a decay, and they give it away as gamma rays. The energies are fixed steps, the same for each nucleus of a kind (@fig:sur-lines shows some of them). A crystal of germanium turns the energy of a ray into an electric pulse. A large pulse means much energy. A small computer sorts the pulses into narrow boxes, and after an hour the boxes show a picture.

::: definition def:sur-gamma-spectrum (Gamma spectrum) {lean="none: a way to sort counts"}
A **gamma spectrum** shows for each energy $E$ how many gamma rays gave this energy to the crystal. The energy is given in kiloelectronvolts, keV.
:::

::: figure fig:sur-soil {fig=p10-04-soil-spectrum width=1}
Gamma rays from soil in a germanium crystal, a model from our own program with tabulated lines. The letters mark seven peaks for the lab in Section 4.8. The scale of the counts goes in powers of ten.
:::

Each box in @fig:sur-soil is a count, and each has its doubt $\sqrt{n}$. That is why the slope is so ragged at the right end, where a box holds only a few clicks. Everything in Sections 4.1 to 4.4 holds for each single box.

## One line, three features {#sec:sur-three-features}

Caesium-137 sends one strong gamma ray, 661.7 keV. (To be exact, its daughter barium-137 sends it, within some minutes.) You would expect one peak and nothing else. The crystal shows more.

::: figure fig:sur-one-line {fig=p10-04-one-line-three-features width=1}
What a crystal shows for rays of one energy, 661.7 keV. Computed for one hit on one electron in the slope, without the noise of counting.
:::

- *The peak.* The whole energy stayed in the crystal. Only this part carries the name.
- *The slope.* The ray hit an electron, gave it a part of its energy, and flew out again. How much it gave depends on the angle, so all smaller values occur.
- *The edge.* The electron gets most when the ray bounces straight back. For 661.7 keV this is 477.3 keV. Between the edge and the peak there is little.

Chapter 5 tells what happens in such a hit. Here one consequence counts: *each strong line puts a slope under all lines to its left.* This slope is a background that the sample made itself, and no iron can keep it away. A weak peak at low energy can drown in it.

So a peak is measured like everything in this chapter. Count what is there, take away what would be there without the peak, and carry both doubts.

::: example ex:sur-peak-area (The area of peak D)
*The question.* Peak D in @fig:sur-soil lies at 609 keV. The nine boxes from 605 to 613 keV hold 1986 clicks. The eight boxes to the left and the eight to the right of them hold 1678 clicks together. How many clicks belong to the peak?

*The ground under it.* Sixteen boxes hold 1678. Nine boxes of the same ground hold $1678 \times 9/16 = 944$.

*The peak.* $1986 - 944 = 1042$ clicks.

*The doubt.* The sides have the doubt $\sqrt{1678} = 41$, and for nine boxes this is $41 \times 9/16 = 23$. So $u = \sqrt{1986 + 23^2} = 50$. The area is $1042 \pm 50$.

*Look back.* The root of 1042 would be 32, and that is too good. Nearly half of the clicks in the window came from the ground, and they bring their doubt with them.
:::

## One name needs two lines {#sec:sur-one-name}

Now take a list and compare. There are thousands of lines in the tables, and a crystal separates two of them only if they are two or three keV apart. So one place on the scale often fits several nuclides. What then?

::: figure fig:sur-lines {fig=p10-04-list-of-lines width=1}
Twelve gamma lines that you meet in soil, with the number of rays for each hundred decays [@iaealivechart2026]. The colour shows which lines belong to one nuclide.
:::

Many nuclides have more than one strong line. If lead-214 is there, you must see 295 *and* 352 keV, and in the right ratio. A second line at its place is a proof that you can ask for. If it is missing, although it should be larger than $L_\mathrm{D}$, the name was wrong.

::: example ex:sur-second-line (Is it bismuth-214?)
*The question.* Peak D lies at 609 keV. The list gives bismuth-214 for this place. What can we test?

*The second line.* Bismuth-214 also has a line at 1120.3 keV with 14.9 rays for each hundred decays, against 45.4 at 609.3 keV. If the crystal saw both equally well, the second area would be $1042 \times 14.9/45.4 = 342$ clicks. A crystal sees rays of high energy less well, so we expect fewer.

*The look.* At 1120 keV the spectrum gives $201 \pm 26$ clicks. The line is there, and it is somewhat smaller than 342, as expected. A third line at 1764.5 keV gives $152 \pm 16$. The name holds.

*Look back.* One line gave an idea, and the second one could have killed it. That it did not is worth more than ten looks at the first line.
:::

Two of our nuclides do not give you this proof. Potassium-40 and caesium-137 have only one strong line each. Their names rest on something weaker: no other nuclide that is likely in the sample has a line there. That is a good reason, but say it openly. *A name from one line is a name with a condition.*

::: pitfall pit:sur-daughters (The line may belong to a daughter)
Books and reports say "radium-226 in soil: 609 keV". But this line comes from bismuth-214, four steps further down the chain. It stands for radium only if nothing was lost on the way, and one of the steps is radon, a gas. Before a laboratory uses this line for radium, it closes the sample in a tight box and waits for about a month. By then mother and daughters go in step (Chapter 3).
:::

## How sharp must the eye be? {#sec:sur-sharp-eye}

Germanium has to be cooled with liquid nitrogen, and it is expensive. A crystal of sodium iodide works in a warm room, but it is less sharp. Its peak at 662 keV is about 80 keV wide, against about 2 keV with germanium [@wikipediagammaspectroscopy2026]. In such a spectrum the 583, 609 and 662 keV of our soil melt into one hill. You see that there is something, but not who it is.

This is the same story as in @fig:sur-two-hills. Two hills are told apart when their distance is large against their width. You can wait for more clicks, or you can make the hills narrower. For soil with its many lines the narrow hill wins. For a single source whose name is known, the warm crystal does the job, and it catches more of the rays.

::: check chk:sur-names-for-peaks
1. Which two features of @fig:sur-one-line would you also see if caesium-137 had been replaced by a source with a line at 1000 keV? Do they move?
2. In a spectrum there is a peak at 583 keV. Which second line do you look for, and where?
3. A peak window holds 500 clicks, and the ground under it is 460 with a doubt of 15. Is there a peak?
4. Why is the name of the peak at 1461 keV less sure in principle than that of the peak at 609 keV?
:::
