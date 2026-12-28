---
title: Weighing the Glue
---

Take two hydrogen atoms and two neutrons, and weigh them. Then weigh one atom of helium-4. It is built from the same parts: two protons, two neutrons, two electrons. Yet the helium is lighter. *Where is the rest?*

## A mass that is missing {#sec:nls-missing-mass}

The masses are known with many digits, from the paths of ions in electric and magnetic fields (@sec:nuc-a-scale-for-single-ions). In this section they come from one evaluation of the year 2020 [@wang2021b].

| Particle | Mass, u |
| :--- | ---: |
| hydrogen-1, the whole atom | 1.00782503 |
| neutron | 1.00866492 |
| helium-4, the whole atom | 4.00260325 |

Two hydrogen atoms and two neutrons have together $2 \times 1.00782503 + 2 \times 1.00866492 = 4.03297990$ u. The helium atom has 0.030377 u less. That is 0.76 percent of its own mass. One gram of helium lacks 7.6 mg, and a school balance would show this if you could weigh the parts first.

::: figure fig:nls-missing-mass {fig=p10-02-the-missing-mass width=1}
On the left pan the parts, on the right pan one helium atom. The electrons are the same on both sides. The scale is a thought: single atoms are weighed by their paths, not on a pan.
:::

::: definition def:nls-missing-mass (Mass defect) {lean="none: a definition"}
The **mass defect** of a nuclide is the mass of its separate parts minus its own mass. The parts are $Z$ hydrogen atoms and $N_\mathrm{n}$ neutrons:
$$\Delta m = Z\,m_\mathrm{H} + N_\mathrm{n}\,m_\mathrm{n} - m.$$
:::

Why hydrogen *atoms*, if we speak about nuclei? Because $m$ is the mass of a whole atom. It contains $Z$ electrons. Then $Z$ hydrogen atoms bring $Z$ electrons too, and they cancel. The electrons of a heavy atom are bound to it, and this adds a small error. It is far below one percent of the energies here.

Nothing was lost on the way. When the parts came together they gave off energy, as gamma rays and as motion, and this energy carried the mass away. For one unit u it is 931.494 MeV [@codata2022].

::: definition def:nls-binding-energy (Nuclear binding energy) {lean="none: a definition"}
The **nuclear binding energy** $E_\mathrm{b}$ is the energy that you must pay to take a nucleus apart into single protons and neutrons.
:::

::: law law:nls-binding (Energy from a mass defect) {lean="none: a relation of measured masses"}
$$E_\mathrm{b} = (Z\,m_\mathrm{H} + N_\mathrm{n}\,m_\mathrm{n} - m)\,c^2$$ {#eq:nls-binding}
All masses are those of whole atoms. With masses in u, multiply by 931.494 MeV/u.
:::

A binding energy is a *debt*, not a store. A nucleus with a large binding energy does not hold this energy in it, ready to come out. It has already given it away. The deeper something lies in a well, the more it costs to lift it out.

::: example ex:nls-helium (How tightly is helium bound?)
*What we want.* The binding energy of helium-4, for the whole nucleus and for each particle.

*The plan.* Mass defect, times 931.494 MeV/u, divided by 4.

*The steps.* The mass defect is 0.030377 u, so $E_\mathrm{b} = 0.030377 \times 931.494 = 28.30$ MeV. For each of the four particles this is 7.07 MeV.

*A second way.* The nucleus of heavy hydrogen, hydrogen-2, has a binding energy of 2.22 MeV. Two of them hold 4.45 MeV. If they join to helium, the masses say that 23.85 MeV come out. The sum is 28.30 MeV again.

*Look back.* To take helium apart costs more than six times as much for each particle as to take apart hydrogen-2 (1.11 MeV). *Keep this large number in mind.* It explains in @sec:nls-price-list why helium can leave a heavy nucleus.
:::

## The curve {#sec:nls-curve}

Do the same for all nuclides. A large nucleus has a large binding energy, because it has many particles. For a fair comparison we divide by their number.

::: figure fig:nls-binding-curve {fig=p10-02-binding-curve width=1 interactive=binding-curve}
Binding energy for each particle, for the nuclides that last and for three long-lived heavy ones, computed from the masses of the evaluation [@wang2021b]. The part between 40 and 80 is drawn again below on a scale that does not begin at zero.
:::

Read it from the left. It rises steeply, with a sharp peak at helium. It reaches 8 MeV at oxygen and goes flat. Its top lies near a mass number of 60, a little below 8.8 MeV. After that it goes down slowly, to 7.57 MeV at uranium.

Both slopes have a reason that you know.

- *On the left* the nuclei are small. Nearly every particle sits at the surface and has few neighbours. A larger nucleus gives each of them more neighbours, up to a limit.
- *On the right* the neighbours no longer increase, but the push of the protons does (@ex:nls-push-inside). It takes away more and more.

Here is the answer to the question of the opening. Of the three, iron holds its particles most tightly, with 8.79 MeV for each. Uranium has 7.57 and helium 7.07 MeV. The largest nucleus is not the strongest, and not the smallest.

::: example ex:nls-iron-and-nickel (Who stands at the top?)
*The question.* Many books print that iron-56 is the most tightly bound nucleus. Is it?

*The numbers.* All in MeV for each particle.

| Nuclide | $E_\mathrm{b}/M$ |
| :--- | ---: |
| iron-56 | 8.7904 |
| nickel-60 | 8.7808 |
| iron-58 | 8.7923 |
| nickel-62 | 8.7946 |

The top is nickel-62. The difference is 0.0042 MeV, one part in two thousand. The masses are known several hundred times better than that, so the order is sure.

*Where does the other sentence come from?* Ask another question: which atom has the smallest *mass* for each particle? For iron-56 it is 0.998838 u, for nickel-62 it is 0.998844 u. Now iron-56 wins. It has more protons among its particles, 26 of 56 against 28 of 62, and a hydrogen atom is lighter than a neutron.

*Look back.* There are two questions, "hardest to take apart" and "lightest for each particle", with two answers. An encyclopedia tells the same story [@wikipedianickelsixtytwo2026]. Say which question you mean.
:::

## Joining and splitting {#sec:nls-join-split}

In every change of nuclei one rule tells the energy. Add the masses before, add the masses after, and take the difference.

::: law law:nls-released (Energy that is set free) {lean="none: a relation of measured masses"}
$$Q = (m_\mathrm{before} - m_\mathrm{after})\,c^2$$ {#eq:nls-released}
$Q$ is positive if the change sets energy free. If the numbers of protons and of neutrons stay the same, $Q$ is also the binding energy after the change minus the binding energy before it.
:::

A change can go by itself only if $Q$ is positive. This sentence will do most of the work of this chapter. But it is only a permission. It does not say when the change comes, or whether it comes at all.

Now look at the curve again. Every way *up* sets energy free, and there are two ways up.

::: figure fig:nls-join-or-split {fig=p10-02-join-or-split width=1}
Two ways to the top of the curve. From the left, small nuclei join. From the right, a large nucleus splits. The arrows show the gain for each particle.
:::

*From the left: joining.* If four hydrogen atoms became one helium atom, 26.73 MeV would come out. That is 0.71 percent of their mass, and seven times as much for each particle as the splitting of uranium gives. The Sun lives on it (@sec:dec-split-and-join).

*From the right: splitting.* Uranium-235 has 7.59 MeV for each particle. Nuclei of the middle, with 90 to 145 particles, have about 8.5 MeV. If a uranium nucleus breaks into two such pieces, each particle gains about 0.9 MeV. For 235 particles that makes about 200 MeV. Chapter 11 tells how this was found.

Between the two lies the flat top. A nucleus of iron or nickel has nowhere to go: neither joining nor splitting sets energy free.

## A million times a fire {#sec:nls-million}

How large are these numbers? Compare them with chemistry, always for *one atom*.

::: figure fig:nls-million {fig=p10-02-million-times-fire width=1}
Energy for one atom or one event, in electronvolts. Each step of the scale is a factor of ten.
:::

- A carbon atom that burns to carbon dioxide sets free 4.1 eV (this is 393.5 kJ for each mole).
- A uranium-238 nucleus that throws out helium sets free 4.27 *million* electronvolts.
- Four hydrogen atoms that become helium: 26.7 million.
- A heavy nucleus that splits: about 200 million.

The factor is about a million, and the reason is in the forces. In a chemical change electrons move a little in fields that reach across an atom. In a nuclear change particles move in a well that is a hundred thousand times narrower and a million times deeper.

That is also why chemistry never notices a missing mass. If 12 g of carbon burn, the products are lighter than carbon and oxygen by 4.4 × 10⁻⁹ g. No balance shows it. The law of conservation of mass is not wrong in the laboratory. It is right to nine digits.

::: check chk:nls-glue
::: figure fig:nls-check-glue {fig=p10-02-check-glue-from-masses width=1}
Masses of three particles, in u.
:::

1. Compute the mass defect of oxygen-16 from @fig:nls-check-glue, and then its binding energy for each particle.
2. Does the point fit on the curve?
3. Somebody says: "Oxygen has a larger binding energy than helium, so there is more energy in it that can come out." What is wrong?
4. Two nuclei of carbon-12, with 7.68 MeV for each particle, and one of magnesium-24, with 8.26 MeV. Would joining set energy free or cost energy? How much?
:::

*A look back.* The balance shows how deep a nucleus lies. Helium lies deep for its size, nickel-62 lies deepest for each particle, and uranium lies a little higher. Now we use the same balance for neighbours with *equal* mass number, and there the differences are small but decide everything.
