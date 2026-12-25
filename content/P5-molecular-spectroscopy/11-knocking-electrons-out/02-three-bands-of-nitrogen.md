---
title: Three bands of nitrogen
---

## Three groups, and one is a row {#sec:pes-three-bands}

::: figure fig:pes-three-bands {fig=p5-11-three-bands-of-nitrogen width=1}
The photoelectron spectrum of nitrogen for photons of 21.22 eV. The places are calculated from the measured constants of the molecule and its ion [@huberherzberg2026; @linstrom2026]. The heights in each band are calculated with @eq:pes-simple-sum, and the tallest line of each band is drawn equally high. Below the axis stands the motion of the electrons, and it runs the other way.
:::

Count the groups in @fig:pes-three-bands. There are three, and each one is a *band*, because one kind of electron left and the ion can be left with different vibrations. The first band begins at 15.58 eV, the second one at 16.70 eV, and the third one at 18.75 eV.

The ladder of P1 has four levels for the ten outer electrons of nitrogen. From the top they are $\sigma$, $\pi$ (two equal ones), $\sigma^*$ and one more $\sigma$. Three of them answer in this picture. Where is the fourth? Its electrons cost more than 21.22 eV. This lamp cannot pay for them, so they do not appear.

*A line that is missing does not say that there is no electron.* It says that the coin was too small.

So the order fits: three bands, three levels from the top. But an order from a list is a weak proof. Another picture with three levels would fit as well. Is there anything in a band that tells what the electron *did*? There is, and it is the row.

## The ion keeps the change {#sec:pes-row}

An electron that flies with 1400 km/s needs about $\qty{2e-16}{s}$ to pass a molecule. The nuclei of nitrogen need $\qty{1.4e-14}{s}$ for one swing, about seventy times as long. So the nuclei stand still while the electron leaves. This is the vertical arrow of Chapter 8.

After the jump the nuclei find themselves in an ion. The ion has its own best distance. Is it the same as in the molecule, the nuclei stay calm, and nearly every electron leaves with the same energy. Is the best distance another one, the nuclei begin to swing. The swing needs energy, and it can take it only in steps. Each step is one line further on.

::: figure fig:pes-valleys {fig=p5-11-three-valleys-of-the-ion width=1}
The valley of nitrogen at the bottom and three valleys of the ion $\ce{N2+}$ above it, calculated from the measured constants [@huberherzberg2026]. The dashed line stands at the length of the molecule. In the second valley it does not hit the floor. The gap in the scale leaves out 14 eV.
:::

Look at the dashed line in @fig:pes-valleys. It meets the first and the third valley close to the floor. It meets the second one on the slope, 7.7 pm away from the floor. This is the long row.

::: definition def:pes-adiabatic (The first line) {lean="none: a name for a measured energy"}
The *adiabatic ionization energy* belongs to the first line of a band. It is the energy between the molecule in its lowest state and the ion in the lowest vibration of the state that is reached. Nothing is left in the vibration.
:::

::: definition def:pes-vertical (The price while the nuclei stand) {concept=vertical-ionization-energy lean="none: a name for a measured energy"}
The **vertical ionization energy** is the price of an electron while the nuclei stand still at the distances of the molecule. In a spectrum it is read at the strongest place of the band.
:::

Where the first line is the strongest one, the two prices are equal within the picture. In the second band of nitrogen they are not. The first line stands at 16.70 eV, and the strongest one at 16.93 eV. A table that gives one number should say which one it means, and many do not.

## The row tells the job {#sec:pes-job}

Now turn it round. You see a row. What do you know about the electron that left?

An electron that holds the two atoms together is missing afterwards. The bond gets weaker and longer. An electron that worked against the bond is missing, and the bond gets shorter. An electron that did neither leaves a bond that is nearly as long as before.

::: law law:pes-length-of-the-row (The row tells the job) {evidence=lab:pes-steps-of-the-ion lean="none: an empirical rule from the constants of ions"}
A long row of lines means that the lost electron changed the length of the bond much. A band with nearly all of its strength in the first line means that the electron did little for this length. The steps of the row are the steps of the vibration of the *ion*, and they are mostly smaller than in the molecule if the electron was bonding, and larger if it worked against the bond.
:::

This is a rule for molecules of two atoms. It comes from measured spectra, and nothing guarantees it for every molecule.

::: figure fig:pes-job {fig=p5-11-row-tells-the-job width=1}
What the electron did, what happens when it leaves, and what you see. The three small spectra are drawn, and the numbers in the last column are those of nitrogen.
:::

How long is a row? Chapter 8 has a count for two equal springs with their floors a distance $d$ apart. The mean number of steps after a vertical jump is
$$ \bar v = \frac{m_\mathrm{r}\,\omega\,d^2}{2\hbar}, \qquad\text{as a number}\qquad \bar v = \frac{m_\mathrm{r}\,\tilde\nu\,d^2}{674\,305}, $$ {#eq:pes-mean-steps}
with the reduced mass $m_\mathrm{r}$ in u, the wavenumber $\tilde\nu$ of the vibration in cm⁻¹ and $d$ in pm. The line with $v$ steps has the share
$$ \frac{\mathrm{e}^{-\bar v}\,\bar v^{\,v}}{v!}. $$ {#eq:pes-simple-sum}
We call this the *simple sum*. The two springs of a molecule and its ion are not equal, so we take the mean of their two wavenumbers for $\tilde\nu$. The result is good for a first look, and the lab shows how good.

::: figure fig:pes-make-the-row {fig=p5-11-make-the-row width=1 interactive=make-the-row}
Three ions with three lengths and their rows, calculated with @eq:pes-simple-sum for the mass and the mean spring of the second band of nitrogen. The longer the way from the dashed line to the floor of the valley, the longer the row.
:::

::: example ex:pes-three-bonds (Three bonds from three rows)
The bond of nitrogen is 109.77 pm long. In the three states of the ion it is 111.64, 117.49 and 107.42 pm [@huberherzberg2026]. The vibrations have 2359 cm⁻¹ in the molecule and 2207, 1904 and 2420 cm⁻¹ in the ion. Which share of each band is in its first line?

*Estimate.* The second change is about four times as large as the first one, and $\bar v$ grows with the square. So its $\bar v$ is more than ten times as large.

*Solution.* The reduced mass is 7.0015 u. The mean wavenumbers are 2283, 2131 and 2389 cm⁻¹.

| Band | $d$, pm | $\bar v$ | first line, $\mathrm{e}^{-\bar v}$ | the lost electron |
| ------ | ------ | ------ | ------ | ------------------ |
| first | +1.87 | 0.083 | 92 % | held the atoms a little |
| second | +7.72 | 1.32 | 27 % | held them strongly |
| third | −2.35 | 0.137 | 87 % | worked against the bond |

*Check.* The shares of the second band are 27, 35, 23, 10 and 3 %. The second line is the strongest, as in @fig:pes-three-bands. A better computation with two unequal valleys gives 26, 32, 22, 12 and 5 %.

*What if you had the row and not the length?* Then you could go back from the row to $d$. But the square hides the sign: a bond that is 7.7 pm shorter would give the same row. The sign comes from the steps, as the next example shows.
:::

::: figure fig:pes-lengths {fig=p5-11-bond-lengths-of-the-ion width=1}
One ruler for four bonds: the molecule and three states of its ion. The lengths are measured [@huberherzberg2026].
:::

Compare this with your forecast. The bonding electron leaves a longer bond and a long row. The electron that worked against the bond leaves a shorter one, and its row is short because the change is small.

::: example ex:pes-steps-inside (The steps are the spring of the ion)
The first two lines of the first band stand at 15.581 and 15.851 eV, those of the second band at 16.699 and 16.931 eV, and those of the third at 18.751 and 19.045 eV. The first step in nitrogen itself is 289 meV. What do the steps say about the three bonds?

*Estimate.* A stiffer spring has larger steps. So the band with the largest step has the stiffest ion.

*Solution.* The steps are 270, 232 and 294 meV. In the first state the ion is a little softer than the molecule, in the second one much softer, and in the third one a little stiffer. The reduced mass is the same, and the stiffness goes with the square of the step. So the second ion has $(232/289)^2 = 0.64$ of the stiffness of the molecule.

*Check.* Softer goes with longer, and stiffer with shorter, in all three rows of the table before.

*What if somebody read the step of the molecule out of this spectrum?* That would be a mistake. A photoelectron spectrum of a cold gas shows the steps of the *ion*. The molecule was in its lowest state before the jump.
:::

## The order can change {#sec:pes-order}

::: figure fig:pes-order {fig=p5-11-order-that-changes width=1}
The first prices of nitrogen and oxygen on one scale [@linstrom2026; @huberherzberg2026]. In nitrogen a $\sigma$ electron costs less than a $\pi$ electron. In oxygen it costs more. The solid line joins $\sigma$ with $\sigma$, and the dashed one joins $\pi$ with $\pi$.
:::

In nitrogen the 2s and 2p levels of the atom lie close enough to mix, and the mixing pushes the upper $\sigma$ above $\pi$. In oxygen the nucleus has one more charge, and the 2s level lies far below the 2p level. They mix little, and $\sigma$ stays below $\pi$. P1 told you this as a story about levels. Here you see it in prices: 15.58 before 16.70 eV in nitrogen, and 16.10 before 18.17 eV in oxygen.

Oxygen has one more lesson. Its first electron comes from $\pi^*$ and costs 12.07 eV. After that one expects one band for each orbital, and there are more. The two $\pi^*$ electrons of oxygen have parallel spins. When a $\pi$ electron leaves, the one that stays behind in its orbital can have its spin with the two others or against them, and these two ions have different energies. *One orbital can give more than one band.* Nitrogen has no single electrons, and there the count is simple.

## A new molecule {#sec:pes-co}

::: check chk:pes-which-orbital
@fig:pes-check-co has the spectrum of carbon monoxide. Nobody can see or smell this gas, and it kills. A detector belongs in each home that burns something [@epaco2026]. Here it is a picture only.

The molecule has ten outer electrons, as nitrogen has. Which band belongs to the electrons that hold the two atoms most strongly? Which electron leaves first, and what did it do for the bond?
:::

::: figure fig:pes-check-co {fig=p5-11-check-which-orbital width=1}
For @chk:pes-which-orbital. Three bands of carbon monoxide. The places are calculated from the constants of the ion [@krupenie1966], and the heights are the shares of the lines, computed in the same report.
:::

::: answer chk:pes-which-orbital
The long row, at 16.5 eV and more, belongs to $\pi$. This electron was bonding, and without it the bond is 11.5 pm longer. The first electron leaves at 14.01 eV, and 96 % of its band is in the first line. It did little for the length. It is the lone pair at the carbon end, the $\sigma$ on top of the ladder. The third band has 69 % in its first line. It belongs to the next $\sigma$ below.
:::

You have now read a spectrum without being told the names. It took three questions: where is it, how long is its row, and how large are its steps.
