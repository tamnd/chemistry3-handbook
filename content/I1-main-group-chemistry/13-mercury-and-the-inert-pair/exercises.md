---
title: Exercises
---

The formulas are @eq:ine-speed, @eq:ine-gamma and @eq:ine-shrink, with $1/\alpha = 137.036$. To break one mole of $\ce{Cl2}$ into atoms costs 243.4 kJ. Molar masses in g/mol: Zn 65.38, Cd 112.41, Hg 200.59.

## First steps

::: exercise exr:ine-five-ions {level=1 kind=computation}
How many electrons has each of the ions $\ce{Cd^2+}$, $\ce{Hg^2+}$, $\ce{Tl+}$, $\ce{Pb^2+}$ and $\ce{Bi^3+}$? Write the last shells of each, from the d shell on. Which three are alike? Which charge would thallium and lead need to look like $\ce{Hg^2+}$?
:::

::: exercise exr:ine-which-mercury {level=1 kind=context}
Metal, salt or methyl compound? Say it for each of the five, and say how it would get into a person, if it does.

- A silver-coloured filling in a tooth.
- A steak of swordfish.
- A fluorescent lamp that has fallen on the floor.
- A white crystal of calomel in a glass case of a museum.
- The red of an old painting, made with vermilion, $\ce{HgS}$.
:::

::: exercise exr:ine-three-jars {level=1 kind=data}
Three closed jars hold 100 g each of zinc, cadmium and mercury, and the labels are lost. Do not open them. A table on the shelf has the volume of the metal and the heat that turns 100 g into single atoms.

| Jar | Volume, cm³ | Heat to atoms, kJ |
| --- | --: | --: |
| A | 11.57 | 99.6 |
| B | 7.39 | 30.6 |
| C | 14.01 | 200 |

Which metal is in which jar? Use the density for one decision and the heat for *one mole* for the other. Which of the three would protect a steel bucket from rust? In which jar would you have seen the answer without any table?
:::

## One more idea

::: exercise exr:ine-gold-gamma {level=2 kind=computation}
Compute $v/c$, $\gamma$ and the shrink of the first orbit for gold, $Z = 79$, and for its light neighbour silver, $Z = 47$. How many kilometres does the first electron of gold make in one second? A jeweller asks: "So my ring is 18 percent smaller than it should be?" What do you answer?
:::

::: exercise exr:ine-cycle-of-thallium {level=2 kind=computation}
@fig:ine-problem-cycle shows the way from $\ce{TlCl}$ to $\ce{TlCl3}$ with one box empty. Fill it. How much does each of the two new bonds pay? For indium the step from $\ce{InCl}$ to $\ce{InCl3}$ gives 351 kJ/mol in place of 111. What does each new bond pay there? Which of the two trichlorides would you keep in a warmer room?
:::

::: figure fig:ine-problem-cycle {fig=i1-13-problem-cycle-of-thallium width=0.85}
For @exr:ine-cycle-of-thallium. Heats in kJ for one mole. One box is empty. Data: [@wagman1968].
:::

::: exercise exr:ine-fish-label {level=2 kind=context}
*Read the label.* @fig:ine-problem-label is an invented tin of tuna. A person of 60 kg eats the whole of it. An expert group of the World Health Organization and the Food and Agriculture Organization advised in 2007 that a person should not take in more than 1.6 µg of methylmercury for each kilogram of the body in a week [@atsdrmercury2024]. Which share of this weekly amount is in the tin? Take all the mercury as methylmercury, and the mean for this kind of tuna, 0.350 µg in one gram [@fdafishlevels2022]. What would the share be with sardines, 0.013 µg in one gram? For whom is the answer not enough, and whom do they ask?
:::

::: figure fig:ine-problem-label {fig=i1-13-problem-fish-label width=0.8}
For @exr:ine-fish-label. An invented label.
:::

::: exercise exr:ine-lamp-in-a-room {level=2 kind=estimation}
An energy-saving lamp of the old kind breaks in a room of 30 m³. Such lamps hold about 4 mg of mercury on average [@epacflmercury2026]. Compute an *upper bound* for the mercury in the air: suppose that all of it turns into vapour at once, and that no air goes in or out. Compare with 0.3 µg/m³, the value that a health agency of the United States gives for people who breathe mercury all year round [@atsdrmercury2024]. Which two suppositions make your number too high? Why may you *not* conclude from your sum that a child can stay in the room, or that nobody can ever use it again?
:::

::: exercise exr:ine-two-ligands {level=2 kind=context views=true}
@fig:ine-problem-shapes has two molecules of a gas, $\ce{HgCl2}$ and $\ce{PbCl2}$, without their names. Count the outer electrons at the metal that are not used in bonds. Then say which drawing belongs to which metal, and why. What does the shape tell you about the word "inert"?
:::

::: figure fig:ine-problem-shapes {fig=i1-13-problem-two-shapes width=0.85}
For @exr:ine-two-ligands. Two molecules, each with one metal atom in the middle and two chlorine atoms.
:::

## Two ideas together

::: exercise exr:ine-derive-speed {level=3 kind=derivation}
Derive @eq:ine-speed. The electron on the first circle is bound with $13.6\,Z^2$ eV, and its energy of motion has the same size. The energy $mc^2$ of an electron at rest is 511,000 eV. Then find the weak point of your derivation for mercury, and repair it. Bohr's rule for the first circle is $p\,r = h/2\pi$, and near the speed of light the momentum is $p = \gamma m v$.
:::

::: exercise exr:ine-small-shrink {level=3 kind=derivation}
For light atoms the shrink is small. Show that then
$$ 1 - \frac{r}{r_0} \approx \tfrac12 (Z\alpha)^2. $$
Compare this short formula with the full one for zinc and for mercury. From which element on is the first orbit more than 1 percent smaller?
:::

::: exercise exr:ine-does-it-exist {level=3 kind=computation}
*Does it exist?* Tin(IV) bromide does: $\ce{SnBr4 -> SnBr2 + Br2}$ costs 134 kJ/mol. The same step costs 186 kJ/mol for the chloride of tin and −30 for the chloride of lead [@wagman1968]. Estimate it for $\ce{PbBr4}$, and give your verdict. How large may the error of your estimate be before the verdict turns?
:::

::: exercise exr:ine-tin-battery {level=3 kind=estimation}
Tin is lighter than lead, and nobody fears it. Why is there no tin battery? Take the simple reaction $\ce{M + MO2 -> 2 MO}$ with two electrons, and the heats of the oxides from the table of @sec:ine-map-lab. Turn the heat into a voltage as if there were no entropy, for tin and for lead. Then ask how much of each voltage is relativity. For lead it is 0.86 V [@ahuja2011]. For tin, let the effect grow with the square of $Z$. What is left of lead's voltage without it?
:::

::: exercise exr:ine-food-chain {level=3 kind=data}
Look at @fig:ine-food-chain. Mercury that is *not* in the methyl compound has other factors in the same lake: $10^{5.7}$ in tiny plants, $10^{5.9}$ in tiny animals and $10^{5}$ in fish [@atsdrmercury2024]. By which factor does each kind change at each step? Which of the two climbs? Give a reason from the way in which each is bound. In many waters methylmercury grows by a factor of about 5 at each step [@atsdrmercury2024]. How many such steps lie between a sardine with 0.013 µg in one gram and a swordfish with 0.995?
:::

::: exercise exr:ine-judge-reasons {level=3 kind=context views=true}
You are the judge. Three students explain why lead stays at +2.

- *Ana:* "Its last two electrons cost more than those of any other element of the group."
- *Bao:* "The bonds that lead makes with these two electrons are too weak to pay for them."
- *Cem:* "Lead atoms are heavy, and heavy atoms react less."

For each, find one element in this chapter that speaks for the sentence or against it. Then write the best answer that you can in three sentences of your own, with two numbers in it. Draw it too: a balance with two pans, once for tin and once for lead.
:::
