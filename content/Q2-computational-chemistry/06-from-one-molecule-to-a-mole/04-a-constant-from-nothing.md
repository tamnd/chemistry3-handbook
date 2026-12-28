---
title: A constant from sums
---

Here comes the moment for which all this was built. We take four molecules and climb the staircase of each. At the end stands an equilibrium constant. Then we open the book.

One step will not be ours yet. $\Delta E$ must come from a program, and our runs for it have not ended (@rem:ens-to-come). So we borrow one heat from the calorimeter and do all the rest by sums. This has a good side, too. It tells us what the sums are worth before a program adds its own mistake.

## Four gases {#sec:ens-four-gases}

$$ \ce{CO + H2O <=> CO2 + H2} $$

This is the *water-gas shift*. A works for ammonia runs it by the tonne, because it makes hydrogen from steam (@def:rfm-water-gas-shift). (Carbon monoxide has no colour and no smell, and it kills [@epaco2026]. We only compute with it, and this volume gives no way to make it.) P3 found its constant from tables (@sec:ext-k-water-gas). We make it from the masses, the shapes and the waves of four molecules, and from one heat.

::: figure fig:ens-gases-of-the-shift {fig=q2-06-gases-of-the-shift width=1}
The four gases of the shift at one scale, with their masses, the number $s$ of equal turns and the number of waves. Two molecules stand on each side of the arrow, and the masses balance.
:::

The reaction is a good case for a first try. Two molecules go in, two come out, so the large flights nearly cancel. All four are small and stiff, so no soft wave can hurt us. For an electronic method it is a hard case, because the bonds on the two sides are of different kinds. So we expect that $\Delta E$ will be the weak step.

::: example ex:ens-gas-shift (From four entropies to K)
All values are at 298.15 K and 1 bar.

*Hydrogen.* It has $M = \qty{2.016}{u}$, $B = \qty{59.32}{cm^{-1}}$ and $s = 2$ [@huberherzberg2026]. The flight gives $12.472\times\ln 2.016 + 108.86 = 117.60$. The turning gives $8.3145\times(\ln(207.22/118.64) + 1) = 12.95$. Together this is $\qty{130.55}{J/(mol K)}$.

*The other three.* We have CO from @lab:ens-with-a-calculator with 197.65 and water from @ex:ens-water-gas with 188.72. The same sum for $\ce{CO2}$ gives 213.79.

*The entropy of the reaction.* $\Delta S = 213.79 + 130.55 - 197.65 - 188.72 = \qty{-42.03}{J/(mol K)}$, so $-T\Delta S = \qty{12.53}{kJ/mol}$.

*The heat.* From the heats of formation, $\Delta H = -393.51 + 110.53 + 241.83 = \qty{-41.15}{kJ/mol}$ [@cox1989].

*The constant.* $\Delta G = -41.15 + 12.53 = \qty{-28.62}{kJ/mol}$, and $K_p = \mathrm e^{28.62/2.479} = 1.03\times10^5$.

*Look back.* The table of 1998 has $1.04\times10^5$ [@janaf1998]. We needed four masses, six constants of turning, a few waves, and one heat.
:::

## Against the book {#sec:ens-against-the-book}

::: figure fig:ens-constant-against-temperature {fig=q2-06-constant-against-temperature width=1}
The constant of the shift. Line: our sums with measured constants and bands, and one measured heat at 298.15 K. Points: the tables of 1998 [@janaf1998]. The place for the constant of a computed $\Delta E$ is open.
:::

What book do we open? The NIST-JANAF tables [@janaf1998], from which P3 took this constant. And now a question that you should ask of each "measured" number: *who measured what?* Nobody shook the four gases in a flask for this column. The tables join heats of reactions, which people measured in calorimeters, with entropies and heats of the gases. And most of these came from the same sums as ours, with constants of turning and waves that people read from spectra.

So be careful with the word "test". Our line agrees with the points so well because both sides did the same sums from the same kind of spectra. It shows that we made no slip, and no more. With a program it will be different. The entropies will then test its *structure and its waves*. The heats will test its $\Delta E$, and there the two sides have nothing in common. (An older table of 1945 gives constants that are about 5 % smaller [@wagman1945]. This is the size of the doubt about the book.)

From 298 to 1500 K the constant falls from $10^5$ to 0.39. It crosses 1 near 1100 K, and there $\Delta G$ changes its sign. Our line stays within 0.03 kJ/mol of the tables on the whole way. The heat has an uncertainty of about 0.2 kJ/mol [@cox1989], so the agreement is better than we have a right to expect.

Why does the constant fall? The reaction gives heat, and it loses entropy. Between 298 and 1500 K both shrink by about a third or less, $\Delta H$ from $-41$ to $-30$ kJ/mol and $\Delta S$ from $-42$ to $-28$ J/(mol K). But $T$ grows to five times its value. So $T\Delta S$ grows, and at last it eats up the heat.

## Where the misfit comes from {#sec:ens-misfit}

A constant is a poor place to look at an error. The factor by which $K_p$ is wrong changes with the temperature, even if the mistake is always the same. So turn it into an energy:
$$ \delta(T) = \Delta G_\text{computed} - \Delta G_\text{table} = -RT\ln\frac{K_\text{computed}}{K_\text{table}}. $$ {#eq:ens-misfit}

Now plot $\delta$ against $T$. If only $\Delta E$ is wrong, $\delta$ is the same at each temperature, and you see a flat line. If the entropy is wrong, the line is tilted, and its slope is $-\delta S$. *One look separates the two.*

::: figure fig:ens-misfit-in-two-parts {fig=q2-06-misfit-in-two-parts width=1}
Two mistakes that we made on purpose. Dashed: $\Delta E$ is too low by 5 kJ/mol. Solid: the number $s$ of hydrogen is forgotten, so its entropy is too high by $R\ln2$. Grey rings: our sums without a mistake.
:::

At 298 K the forgotten $s$ costs 1.7 kJ/mol, and the wrong energy costs 5. Near 870 K the two mistakes are equally large. In the heat the entropy is the worse one: at 1500 K it costs 8.6 kJ/mol. So a method that looks good at room temperature can fail in a hot oven, and the other way round.

A real misfit is a mixture. Its start at the left tells of the energy, and its slope tells of the entropy. The line of a program for these four gases will stand here, one for each method (@rem:ens-to-come).

## How far to trust it {#sec:ens-how-far}

What is an error of the energy worth in a constant? The factor is $\mathrm e^{\delta/(RT)}$:

| Error of $\Delta G$ | at 298 K | at 500 K | at 1000 K |
| --- | ---: | ---: | ---: |
| 1 kJ/mol | 1.5 | 1.3 | 1.1 |
| 2 kJ/mol | 2.2 | 1.6 | 1.3 |
| 5 kJ/mol | 7.5 | 3.3 | 1.8 |
| 10 kJ/mol | 56 | 11 | 3.3 |

Now go through the steps and ask what each can spoil.

- *The energy.* This is the step to doubt first. No sum of this chapter can repair it. Chapter 12 shows how to compare a method with measured values, and how to say its error.
- *The zero-point energy.* All waves that are 2 % too high make it 2 % too large, about 1 kJ/mol for water. In a reaction a part cancels.
- *The heat and $pV$.* For stiff molecules there is hardly a way to get them wrong.
- *The entropy of a small stiff gas.* The sums hit the tables to about 0.1 J/(mol K), or 0.04 kJ/mol. The only trap is $s$.
- *The entropy of anything that twists.* Here the errors can be larger than those of the energy, and nothing in the output warns you. The next section is about this.

So do not write "$K = 1.034\times10^5$" under a computed $\Delta E$. If you trust the energy to 5 kJ/mol, then your constant at room temperature lies somewhere between $10^4$ and $10^6$. *That is a true sentence, and it is worth more than four digits.*

::: figure fig:ens-check-sign-of-misfit {fig=q2-06-check-sign-of-the-misfit width=1}
Two constants against $1000/T$, one from a table and one computed, for the first question. The lines are drawn for this question and belong to no real reaction.
:::

::: check chk:a-constant-from-nothing
1. In @fig:ens-check-sign-of-misfit a computed constant lies above the one of the table at low temperature, and the two meet in the heat. Is the computed $\Delta E$ too low or too high?
2. $\Delta E$ is wrong by 5 kJ/mol. By which factor is $K_p$ wrong at 298 K, and at 1000 K?
3. Why does a wrong $s$ for one of the four gases give the same factor in $K_p$ at each temperature?
:::
