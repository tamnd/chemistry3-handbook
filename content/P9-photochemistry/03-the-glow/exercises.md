---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. All light here is on paper, and no problem asks you to light anything. Where a problem does not name a source, its numbers are invented.

Useful numbers: a wavenumber in cm⁻¹ is $10^7$ divided by the wavelength in nm. A mole of photons has $119{,}627\ \mathrm{kJ\,nm/mol}$ divided by the wavelength, or 0.011963 kJ/mol for each cm⁻¹.

## First steps

::: exercise exr:glo-shift-of-a-dye {level=1 kind=computation}
A red dye takes light best at 550 nm and glows at 580 nm. A dye for the ultraviolet takes light at 350 nm and glows at 380 nm.

1. Compute both Stokes shifts in cm⁻¹.
2. How large is each cooling of the red dye, if the two are equal?
3. A third dye takes light at 350 nm too, and its shift is as large as that of the red dye. Where does it glow?
:::

::: exercise exr:glo-heat-in-a-mole {level=1 kind=computation}
The red dye of the last problem has the quantum yield 0.80. It takes one mole of photons of 550 nm.

1. How much energy goes in?
2. How much comes out as light of 580 nm?
3. How much stays as heat? Split it into two parts: the heat of the molecules that glow, and the heat of those that do not.
4. How much heat would stay if the yield were 1?
:::

::: exercise exr:glo-which-is-the-glow {level=1 kind=context views=true}
**Three ways in, three ways out.** The upper row of @fig:glo-problem-which shows the absorptions of the dyes A, B and C. The lower row shows three glows in another order.

1. Which glow belongs to which dye? Give for each pair the one thing that decided it.
2. Read $E_{00}$ of each dye.
3. Take dye B and say it in three views: what you would *see*, what the *molecule* does, and what the *curves* show.
:::

::: figure fig:glo-problem-which {fig=p9-03-problem-which-glow width=1}
For @exr:glo-which-is-the-glow. The absorptions and the glows of three invented dyes, on one axis of wavenumbers.
:::

::: exercise exr:glo-bright-pen {level=1 kind=context}
**The line that is brighter than the paper.** White paper gets 100 blue and 100 green photons in a moment. It throws back 90 of each. A line of a yellow-green marker beside it takes 95 of the blue photons and turns them into green ones with the yield 0.80. Of the green photons it throws back 90, and of the blue ones none.

1. How many green photons leave the marker line, and how many leave the paper?
2. Why does the line look brighter than the paper?
3. Which of the two sends out more photons in all?
4. In red light the line looks no brighter than the paper. Why?
:::

## Two ideas at once

::: exercise exr:glo-find-e00 {level=2 kind=data}
**The fold of the green protein.** @fig:glo-problem-e00 shows both curves of EGFP. They are measured [@fpbasespectra2026].

1. Read the wavenumber of the crossing. What is $E_{00}$ for a mole?
2. Read the two tops. Where is the middle between them? How far is it from the crossing?
3. How much heat stays in the first cooling and how much in the second, if a molecule takes light at the one top and glows at the other?
4. Would you call the mirror good? Name one place where it fits and one where it does not.
:::

::: figure fig:glo-problem-e00 {fig=p9-03-problem-mirror-e00 width=1}
For @exr:glo-find-e00. The way in and the way out of EGFP. Each curve has its highest point at 1.
:::

::: exercise exr:glo-two-dyes-one-yield {level=2 kind=derivation}
**Equal yields, unequal hurry.** Dye A has $k_\mathrm{f} = 2.0\times10^{8}\ \mathrm{s^{-1}}$ and dye B has $5.0\times10^{7}\ \mathrm{s^{-1}}$. Both have the yield 0.50.

1. How long does each excited dye live?
2. Which of the two has the stronger absorption, if both glow at the same colour? By about which factor?
3. Something is added to both flasks. It opens a new way out with $1.0\times10^{8}\ \mathrm{s^{-1}}$. Count the fates again. What are the two yields now?
4. Derive a formula for the new yield from the old yield $\Phi$, the old lifetime $\tau$ and the rate constant $k$ of the new way. Which dyes are hard to disturb?
:::

::: exercise exr:glo-three-lamps {level=2 kind=context views=true}
**One dye, three lamps.** @fig:glo-problem-lamps shows the absorption of a dye. It glows at 500 nm and keeps both rules of @sec:glo-two-ways. Three lamps send the same number of photons into three thin, equal solutions.

1. Draw the three glows on one sheet.
2. How much heat does each lamp leave for a mole of photons that are *taken* and come out again?
3. Now the lamps have the same *power* and not the same number of photons. What are the heights of the three glows, if the strongest is 1?
4. Say in the three views what is the same and what is different for the lamps of 300 and 450 nm.
:::

::: figure fig:glo-problem-lamps {fig=p9-03-problem-three-lamps width=1}
For @exr:glo-three-lamps. The absorption of an invented dye. The three lines are the lamps.
:::

::: exercise exr:glo-triangle-band {level=2 kind=computation}
**A band made of straight lines.** @fig:glo-problem-triangle shows a band as a triangle. Its middle is at 22,000 cm⁻¹. The dye glows at 19,000 cm⁻¹, and its solution has $n = 1.33$.

1. Find the area of the triangle and from it the integral of $\varepsilon/\tilde\nu$. Take the place of the middle for the whole band.
2. Compute $k_\mathrm{f}$ and the natural lifetime.
3. The glow is measured, and it dies away with the lifetime 3.2 ns. What is the quantum yield?
4. A second dye has the same triangle, half as high and twice as wide. What changes in your results?
:::

::: figure fig:glo-problem-triangle {fig=p9-03-problem-triangle-band width=0.9}
For @exr:glo-triangle-band. An invented band.
:::

::: exercise exr:glo-filter {level=2 kind=estimation}
**How much does a shift matter?** An instrument lights a protein with one colour. A filter in front of the detector must stop this light, so it lets pass only what is at least 15 nm further to the red. The table comes from the open curves [@fpbasespectra2026].

| Protein | Light in, nm | Height of the way in | Filter begins, nm | Share of the glow that passes |
| :--- | ---: | ---: | ---: | ---: |
| mVenus | 515 | 1.00 | 530 | 0.70 |
| mVenus | 505 | 0.63 | 520 | 0.91 |
| mVenus | 490 | 0.36 | 505 | 1.00 |
| EGFP | 489 | 1.00 | 504 | 0.81 |
| EGFP | 470 | 0.78 | 485 | 0.99 |
| mTurquoise2 | 435 | 1.00 | 450 | 1.00 |

: Three proteins behind a filter.

1. Which colour would you choose for each protein?
2. What does the small shift of mVenus cost, compared with mTurquoise2?
3. A worse filter needs 30 nm. For mVenus at 515 nm it lets 0.41 of the glow pass. Is a bluer light worth it now? What would you need to know?
4. In a strong solution a small shift has another drawback. Which one? (@fig:glo-three-proteins helps.)
:::

::: exercise exr:glo-paint {level=2 kind=context}
**Check a sentence.** A tin says: "This paint gives back more light than falls on it." On a wall fall 100 visible photons and 20 ultraviolet ones. The paint throws back 92 of the visible ones. It takes 18 of the ultraviolet ones and turns them into blue light with the yield 0.60.

1. How many visible photons leave the wall? Is the sentence true for them?
2. Is it true for all photons? For the energy?
3. Repair the sentence with one word.
4. Would the paint be as white in a room whose lamp has no ultraviolet light?
:::

## Longer ones

::: exercise exr:glo-twice-one-cooling {level=3 kind=derivation}
**Why twice.** Two valleys are parabolas with the same spring. The upper one is higher by $E_0$ and shifted to the side.

1. Let $\lambda$ be the energy that the molecule has above the lowest point of the upper valley, right after the arrow up. Show that the second cooling is $\lambda$ as well.
2. Write the two arrows with $E_0$ and $\lambda$, and show that the Stokes shift is $2\lambda$. (Here all energies are in cm⁻¹, and the rungs are left out.)
3. EGFP has a shift of 768 cm⁻¹. How large is one cooling, in cm⁻¹ and in kJ/mol?
4. Now the upper spring is weaker, so that the force constant is only 0.8 times the lower one. What are the two coolings and the shift? Where does the middle of the two arrows lie?
5. Say in one sentence what a table of Stokes shifts does *not* tell you.
:::

::: exercise exr:glo-moving-glow {level=3 kind=data}
**A glow that moves.** A dye with a long arrow of charge is lit by a very short flash in a liquid that turns slowly. @fig:glo-problem-moving shows where the top of its glow stands.

| Time after the flash, ps | 0 | 25 | 50 | 100 | 200 | 400 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Top of the glow, cm⁻¹ | 20,500 | 19,123 | 18,288 | 17,474 | 17,064 | 17,001 |

: Invented measurements.

1. Which colour does the glow have at the start and at the end, in nm?
2. What moves during this time, and what does not?
3. The distance from the end falls by the same factor in equal times. Find the time in which it falls to 37 percent.
4. The detector looks only at light near 490 nm. What does it see? What does another detector see that looks at 588 nm?
5. The dye lives 3 ns. Where is the top of the glow, if a slow instrument adds up all photons? And where, if the dye lived only 20 ps?
:::

::: figure fig:glo-problem-moving {fig=p9-03-problem-moving-glow width=1}
For @exr:glo-moving-glow. The open rings are the invented measurements of the table.
:::

::: exercise exr:glo-shadow-does-not-fit {level=3 kind=data}
**The shadow does not fit the person.** A solution takes light at 450, 380 and 300 nm. Its absorption has the heights 1.00, 0.60 and 0.30. Its excitation spectrum has the heights 1.00, 0.15 and 0.30. The glow has the same shape each time.

1. Compute for each colour how well a photon that is taken leads to a glow, compared with 450 nm.
2. Give two explanations for the value at 380 nm. One of them is about one kind of molecule, the other about two.
3. One of your explanations has trouble with the value at 300 nm. Which one, and why?
4. In the other explanation: which share of the absorption at 380 nm belongs to which substance?
5. Name one experiment that decides between the two.
:::

::: exercise exr:glo-frozen-glass {level=3 kind=context}
**Bright only when it is frozen.** A dye has two flat rings with one bond between them. In ethanol at room temperature its yield is 0.002. In ethanol that has been frozen to a clear glass at 77 K its yield is 0.70. Its $k_\mathrm{f}$ is $2.0\times10^{8}\ \mathrm{s^{-1}}$ in both.

1. How long does the excited dye live in each case?
2. How fast is the sum of all ways without light in each case?
3. Tell in five sentences what the glass does. Use the words "twist" and "neighbours".
4. The top of the glow stands at 560 nm in the liquid and at 480 nm in the glass. The absorption has hardly moved. Explain this too. Is it the same cause?
5. A friend says: "In the cold everything is slower, so the glow is slower as well, and that is why it is stronger." What is right in this sentence and what is wrong?
:::

::: exercise exr:glo-yield-from-lifetime {level=3 kind=estimation}
**A yield without a reference.** You have the absorption of a dye and one lifetime, and no reference and no counter of photons. The band has $\varepsilon = 80{,}000$ L/(mol cm) at its top at 20,000 cm⁻¹, and it is 1,500 cm⁻¹ wide at half its height. The glow is at 19,000 cm⁻¹, the solvent has $n = 1.36$, and the lifetime is 1.2 ns.

1. Estimate the integral of $\varepsilon/\tilde\nu$ with a box.
2. Compute $k_\mathrm{f}$, the natural lifetime and the yield.
3. Say how far you trust each number that you put in. Give a range for the yield.
4. For another dye the same road gives a yield of 1.4. Name three reasons that are possible, and say which one you would test first.
:::
