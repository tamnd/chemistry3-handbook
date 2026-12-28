---
title: Around a Square
---

How do you measure the acid constant of a substance that lives for a few nanoseconds? For a titration you need a burette, some minutes and a substance that waits. Förster found a way that needs none of this. He did not go to the corner that he could not reach. He went round.

## Four corners {#sec:nap-four-corners}

There are four substances in this story, and you can put them on the corners of a square. At the bottom left is the dark acid, HA. At the bottom right is its dark base, A⁻, together with the proton that has gone to the water. At the top stand the two excited ones, HA\* and A⁻\*.

The two upright sides are light. They have the energies between the lowest rungs of the two states. This energy has the sign $E_{00}$, for it goes from rung zero to rung zero. We give it for one mole of molecules. The two level sides are the loss of a proton: at the bottom in the dark, at the top in light.

::: figure fig:nap-square {fig=p9-08-around-the-square width=1 interactive=around-the-square}
The cycle of Förster for 2-naphthol, with energies in kJ/mol. Three sides are known, and the fourth follows. On the web page you go round the square step by step.
:::

You know this trick. It is the law of Hess (@law:hea-hess): the way does not matter, only the start and the end. From HA in the dark to A⁻\* in light there are two ways. You can take the photon first and lose the proton later. Or you can lose the proton first and give the photon to the base. Both must cost the same.

::: derivation der:nap-forster (The fourth side of the square) {lean="none: a sum of steps round a cycle, and one division"}
**What we want.** The acid constant of HA\*, from the acid constant of HA and two energies of light.

**Step 1. First way.** Up on the left, then across the top: $E_{00}(\ce{HA}) + \Delta G^{\circ *}$.

**Step 2. Second way.** Across the bottom, then up on the right: $\Delta G^\circ + E_{00}(\ce{A-})$.

**Step 3. Equal.** The two ways have the same start and the same end. So
$$ \Delta G^{\circ *} = \Delta G^\circ - \left[E_{00}(\ce{HA}) - E_{00}(\ce{A-})\right] . $$ {#eq:nap-square}

**Step 4. From energy to p$K_\mathrm{a}$.** For the loss of a proton $\Delta G^\circ = -RT\ln K_\mathrm{a} = RT\ln 10 \cdot \mathrm{p}K_\mathrm{a}$, and the same holds with stars. Divide by $RT\ln 10$, and the law below stands there.

**What we took for granted.** $E_{00}$ is an energy, and we used it as a free energy. This is right when a molecule and its excited form have the same entropy, or when the two differences are the same for the acid and for the base.

**Check.** If acid and base take light of the same energy, the bracket is zero, and light does not change the acid. If the acid needs the larger photon, the bracket is positive and p$K_\mathrm{a}$ falls.
:::

::: law law:nap-forster-cycle (The Förster cycle) {lean="none: follows from a cycle, with equal entropies as its assumption"}
The **Förster cycle** joins an acid, its base and their excited forms. It gives
$$ \mathrm{p}K_\mathrm{a}^* = \mathrm{p}K_\mathrm{a} - \frac{E_{00}(\ce{HA}) - E_{00}(\ce{A-})}{RT\ln 10} . $$ {#eq:nap-forster}
At 25 °C the denominator is 5.708 kJ/mol.
:::

So the rule of thumb is a rule for the eyes. *If the base takes and gives light of longer wavelengths than the acid, then light makes the acid stronger.* You can say this from two colours in a table, without any computation.

::: example ex:nap-ten-kilojoules (What is a step of light worth?)
*The question.* The acid needs 10 kJ/mol more than its base to get up. How much does p$K_\mathrm{a}$ fall? And how much for a tenth of an electronvolt?

*Guess first.* One unit costs 5.7 kJ/mol. So 10 kJ/mol is a little less than two units.

*Work.* $10/5.708$ = 1.75 units. One electronvolt for each molecule is 96.485 kJ/mol, so 0.1 eV is 9.65 kJ/mol, and this is 1.69 units.

*Look back.* A tenth of an electronvolt near 400 nm is a shift of 13 nm. You hardly see it on a spectrum. The acid constant changes by a factor of 50.
:::

::: figure fig:nap-energies-to-strength {fig=p9-08-energies-to-strength width=1}
The fall of p$K_\mathrm{a}$ against the difference of the two energies of light. The line is @eq:nap-forster at 25 °C. The dots are the values that the literature gives for three photoacids and for fluorescein.
:::

## Which number is the energy? {#sec:nap-which-number}

Where do you read $E_{00}$? Nowhere on a table of maxima. A molecule takes light and lands on a higher rung, so the absorption asks for too much. It gives light and lands on a higher rung again, so the glow brings too little. The energy from the lowest rung to the lowest rung lies in between, and a common estimate is the mean of both [@hurley2021; @yucknovsky2025].

::: example ex:nap-from-four-numbers (2-Naphthol from four numbers)
*The question.* The acid takes light at 329 nm and glows at 360 nm. The base has 350 and 425 nm. In the dark p$K_\mathrm{a}$ is 9.5. What is p$K_\mathrm{a}^*$?

*Guess first.* Both numbers of the base are longer. So the acid gets stronger.

*Work.* A mole of photons carries $119{,}627/\lambda$ in kJ/mol (@eq:mea-mole-of-photons).

| Form | absorption | glow | mean |
| --- | --- | --- | --- |
| ArOH | 363.6 | 332.3 | 348.0 |
| ArO⁻ | 341.8 | 281.5 | 311.6 |

The difference, taken before rounding, is 36.3 kJ/mol, and this is $36.3/5.708$ = 6.4 units. So p$K_\mathrm{a}^* = 9.5 - 6.4$ = 3.1.

*Look back.* The literature has 2.8 and 3.3. The estimate lies between them. With the absorption by itself you would get 5.7, and with the glow by itself 0.6. *Never go round the square with one colour only.*
:::

Why do the two readings differ so much? One reason is the water. It turns itself to the new cloud before the light comes out, and it does this more strongly around a charged base than around an acid without charge. The mean of the two readings halves this error but does not remove it. So a p$K_\mathrm{a}^*$ from maxima is good to about one unit. A second way is to watch the glow while the pH changes, and a third is to measure how quickly the proton leaves and comes back [@sulzner2025].

::: figure fig:nap-two-titrations {fig=p9-08-two-titrations width=1}
Two curves for one molecule: the share of the base against pH in the dark, and the share that the excited molecules would reach if they had time. The distance of the two is the change of p$K_\mathrm{a}$. A model with the values of 2-naphthol.
:::

## Does light make every acid stronger? {#sec:nap-every-acid}

After such an example it is easy to think so. Look at the bracket in @eq:nap-forster again. It can be positive, it can be zero, and it can be negative.

*Zero.* Fluorescein is a strong yellow-green dye and a weak acid with p$K_\mathrm{a}$ = 6.4. In light it has 6.3. The authors say it plainly: fluorescein is not a photoacid [@hurley2021].

*Negative.* Quinoline is a ring system with a nitrogen atom, and the nitrogen can take a proton. In the excited molecule the cloud moves *to* the nitrogen, and the base becomes stronger. For one molecule of this family the p$K_\mathrm{a}$ of the form with the proton goes from 4.0 up to 14.1 [@sittig2021]. Here light makes the *acid weaker*, by ten powers of ten. Some excited bases of this kind can pull a proton out of water itself [@antalicz2023].

::: figure fig:nap-bases {fig=p9-08-bases-get-stronger-too width=1}
Four molecules and what light does to them. The two with an OH group on a system of rings become stronger acids. Fluorescein stays where it is. The quinoline becomes a stronger base.
:::

::: misconception mis:nap-every-acid (Light makes every acid stronger)
*Why people think so.* The famous examples do it, and "more energy" sounds like "stronger".

*What is wrong* (@sec:nap-every-acid). The sign comes from the cloud. If light takes cloud away from the place that holds the proton, the acid gets stronger. If light brings cloud there, it gets weaker. And an acid that takes no light, such as vinegar in the sun, does not change at all.

*A test.* Compare the colours. A base with longer waves than its acid means a stronger acid in light. A base with shorter waves means a weaker one.
:::

::: check chk:nap-one-side-missing
In @fig:nap-check-square three sides of the square of an invented acid have numbers, in kJ/mol.

1. What stands at the fourth side?
2. Is the molecule a photoacid?
3. What is p$K_\mathrm{a}$ in the dark, and what is it in light?
:::

::: figure fig:nap-check-square {fig=p9-08-check-around-the-square width=0.8}
For @chk:nap-one-side-missing. The numbers are invented.
:::
