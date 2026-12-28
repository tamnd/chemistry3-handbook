---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture, or numbers from somebody else. Three stars can take an evening, and each of them has a hint in the solutions. Substances without a name are invented. No problem asks for a lamp, a dye or a salt. Take 25 °C, $RT\ln 10$ = 5.708 kJ/mol and $F$ = 96.485 kJ/(mol V).

## First steps

::: exercise exr:nap-five-units {level=1 kind=computation}
**Five units.** An acid has p$K_\mathrm{a}$ = 8.0 in the dark and 3.0 in light.

1. By which factor does it become stronger, and how much energy is this for a mole?
2. Which share has lost the proton at pH 5 in the dark? Which share would have lost it in light, with enough time?
:::

::: exercise exr:nap-missing-corner {level=1 kind=data views=true}
**Which side is missing?** @fig:nap-problem-corners shows two squares, and each has one number missing.

1. Square A is about a proton, in kJ/mol. Find the missing side. What are p$K_\mathrm{a}$ and p$K_\mathrm{a}^*$?
2. Square B is about an electron, in volts. Find the missing potential.
3. In which of the two squares does the light go up on the left and on the right with different energies, and why not in the other?
:::

::: figure fig:nap-problem-corners {fig=p9-08-problem-missing-corners width=1}
For @exr:nap-missing-corner. The numbers are invented.
:::

::: exercise exr:nap-dye-in-volts {level=1 kind=computation}
**A dye with 2.5 eV.** A dye has $E_{00}$ = 2.50 eV for each molecule, $E^\circ(\ce{M+}/\ce{M})$ = +1.40 V and $E^\circ(\ce{M}/\ce{M-})$ = −1.00 V, on the scale of the hydrogen electrode.

1. What are the two potentials of the excited dye?
2. Which wavelength belongs to 2.50 eV?
3. Water of pH 7 takes electrons at −0.41 V. Can the excited dye give one by energy? Can the dark dye?
:::

::: exercise exr:nap-partner-before {level=1 kind=context}
**Too late for the party.** A student lights a solution of a dye with a lifetime of 5 ns, switches the lamp off, and pours in the partner one second later. Nothing reacts. "The energies were right", she says.

1. How many lifetimes is one second?
2. What must be in the glass, and when, so that the reaction has a chance?
3. Why does the same student have no such problem with an acid and a base?
:::

## Two ideas at once

::: exercise exr:nap-two-wavelengths {level=2 kind=computation}
**From two colours.** An acid takes light at 380 nm and glows at 430 nm. Its base takes light at 430 nm and glows at 490 nm. In the dark p$K_\mathrm{a}$ is 8.5.

1. Say without a computation whether the acid gets stronger in light.
2. Compute p$K_\mathrm{a}^*$ from the means.
3. Compute it again with the absorption by itself and with the glow by itself. How far apart are the two? What does this tell you about the doubt of your result?
:::

::: exercise exr:nap-three-fates {level=2 kind=derivation}
**Count the fates.** An excited acid can shine ($k_\mathrm{f}$), lose its energy as heat ($k_\mathrm{nr}$) or lose its proton ($k_\mathrm{PT}$). Look at @fig:nap-clock.

1. Write the three shares. Show that their sum is 1.
2. Call the yield of its glow $\Phi_0$ in a liquid that takes no proton, and $\Phi$ in water. Show that $\Phi_0/\Phi = 1 + k_\mathrm{PT}\,\tau_0$, if nothing else changes.
3. An acid with $\tau_0$ = 5.0 ns has $\Phi_0$ = 0.50 and $\Phi$ = 0.05. How large is $k_\mathrm{PT}$? You have now measured the speed of a proton with two brightnesses and one lifetime.
:::

::: exercise exr:nap-two-dyes {level=2 kind=data views=true}
**Two dyes and two partners.** In @fig:nap-problem-dyes you see two excited dyes, S and T, with their lifetimes, and two partners. The partners meet a dye with $7.4 \times 10^{9}$ L/(mol s), and a jump that goes downhill happens at the first meeting.

1. Which dye can give an electron to which partner by energy?
2. The partner P stands at 1.0 mmol/L. Which share of S and which share of T reaches it in time?
3. How much of P would S need to do as well as T does with 1.0 mmol/L?
4. Which dye do you take for P and which for R? Say in one sentence what each of them is good for.
:::

::: figure fig:nap-problem-dyes {fig=p9-08-problem-two-dyes-one-partner width=1}
For @exr:nap-two-dyes. The numbers are invented.
:::

::: exercise exr:nap-lost-on-the-way-back {level=2 kind=data}
**What is left to save.** The excited ion of ruthenium gives an electron to a partner. Take +1.29 V for (Ru³⁺/Ru²⁺) and −0.81 V for (Ru³⁺/Ru²⁺\*), as in @fig:nap-way-back. Three partners have −0.69, −0.52 and −0.20 V. The last one is invented.

1. Compute for each partner the volts that the jump forward spends, and the volts that stand in the liquid afterwards.
2. Which part of the 2.10 V stands there, in per cent?
3. Which partner saves the most? Why might a chemist still choose another one? Look at @fig:nap-reach.
:::

::: exercise exr:nap-water-touched {level=2 kind=estimation}
**How many waters?** An excited acid lives 10 ns in water.

1. Estimate how many new water molecules it meets in this time. Water has 55 mol/L, and @eq:cro-limit gives $7.4 \times 10^{9}$ L/(mol s).
2. How many does pyranine meet in its 90 ps?
3. An acid loses its proton in 10 ns in the mean. Which share of the meetings leads to a loss? What does this say about the water molecule that takes the proton?
:::

::: exercise exr:nap-check-a-sentence {level=2 kind=context}
**"In light this molecule becomes a battery."** You read this sentence in a magazine, about a dye like the ion of ruthenium.

1. What is right about it? Name the two poles and the voltage.
2. What is wrong about it? Think of the time, and of what connects the two poles.
3. Write a sentence of the same length that is right.
:::

## An evening's work

::: exercise exr:nap-one-light-two-volts {level=3 kind=derivation}
**One light, two potentials.** The dark molecule has $E^\circ(\ce{M+}/\ce{M}) = a$ and $E^\circ(\ce{M}/\ce{M-}) = b$. The light lends $L = E_{00}/F$.

1. Show that light moves the two potentials by the same length and in opposite directions.
2. Two excited molecules meet, and one gives an electron to the other: $\ce{2 M}^* \to \ce{M+} + \ce{M-}$. Show that the jump is $2L - (a - b)$.
3. How large must $L$ be so that this goes downhill?
4. Test the condition with the ion of ruthenium. Why does this reaction hardly matter in weak light, although it goes downhill?
:::

::: exercise exr:nap-jump-of-ph {level=3 kind=estimation}
**A jump of the pH.** One cubic centimetre of water has pH 7. A flash excites a photoacid in it, so that $1.0 \times 10^{-5}$ mol/L of protons are set free.

1. To which pH does the water jump?
2. The light had 400 nm, and each photon gave one proton. How much energy did the flash bring? How much would it warm the water if all of it became heat?
3. A proton and its base find each other with about $1 \times 10^{11}$ L/(mol s). Estimate how long the jump lasts.
4. Somebody asks why one does not simply drop acid into the water. What is your answer?
:::

::: exercise exr:nap-glow-in-two-steps {level=3 kind=data}
**A glow in two steps.** @fig:nap-problem-steps shows the share of the base in the glow of an invented acid, against pH. The light goes to the acid and the base alike. The excited acid lives 6.0 ns without the loss of a proton, and so does the excited base.

1. Read the height of the flat piece. How large is $k_\mathrm{PT}\,\tau_0$, and how large is $k_\mathrm{PT}$?
2. Read p$K_\mathrm{a}$ from the upper step. Why is it the constant of the *dark* acid?
3. At the lowest pH the protons of the water go back to the excited base with $k_\mathrm{b}[\ce{H3O+}]$, and $k_\mathrm{PT}/k_\mathrm{b} = K_\mathrm{a}^*$. Show that the share of the base at the lower step is $K/(1 + K + K \cdot 10^{\mathrm{p}K_\mathrm{a}^* - \mathrm{pH}})$ with $K = k_\mathrm{PT}\,\tau_0$.
4. Where is the middle of the lower step? Find p$K_\mathrm{a}^*$ from it. It is not the middle itself.
:::

::: figure fig:nap-problem-steps {fig=p9-08-problem-glow-in-two-steps width=1}
For @exr:nap-glow-in-two-steps. The numbers are invented.
:::

::: exercise exr:nap-leaf {level=3 kind=context}
**Why a leaf keeps them apart.** In a leaf an excited chlorophyll gives an electron to a partner, and this one to the next, and again, until the electron is several nanometres away. Each step costs some of the volts that the light has lent.

1. What would happen without the chain, with one partner that keeps the electron where it is?
2. The chain spends energy at each step. Why does it pay all the same?
3. A chemist wants to copy this with the ion of ruthenium and one partner. Suggest two different ways to keep the electron from going home, and say what each of them costs.
:::

::: exercise exr:nap-star-and-speed {level=3 kind=data}
**Stronger and quicker?** Three photoacids lose their proton to water. The numbers are from two papers and a review [@hurley2021; @sulzner2025; @kaiser2021].

| Photoacid | p$K_\mathrm{a}^*$ | $k_\mathrm{PT}$, s⁻¹ |
| --- | --- | --- |
| pyranine | 0.4 | 1.1 × 10¹⁰ |
| B, a relative of pyranine | −3.9 | 3 × 10¹¹ |
| HMCH, another family | −5.5 | 9.1 × 10¹¹ |

1. Plot $\log_{10}k_\mathrm{PT}$ against p$K_\mathrm{a}^*$. By how much does the rate constant change for one unit?
2. A new relative of pyranine has p$K_\mathrm{a}^*$ = −2.0. Estimate its rate constant and its time.
3. All three are in a liquid in which another loss shortens $\tau_0$ to 0.10 ns. Which shares lose the proton?
4. Would you use your line for an acid with p$K_\mathrm{a}^*$ = −9? And for 2-naphthol with 2.8? Give a reason for each.
:::
