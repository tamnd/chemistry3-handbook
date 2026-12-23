---
title: Three oxides
---

Five metals burn in the same air, and you would expect five oxides with one formula, $\ce{M2O}$. Lithium does what you expect. Sodium makes its oxide together with much $\ce{Na2O2}$, a peroxide. With potassium $\ce{KO2}$ joins in, and rubidium and caesium make nothing but $\ce{RbO2}$ and $\ce{CsO2}$ [@wikipediaalkalimetal2026]. Look at the last one. Has caesium the oxidation number +4? After the second electron of the first section you know that this cannot be. Something is different with the oxygen.

## Oxygen in three sizes of debt {#sec:alm-three-anions}

An oxygen molecule can take electrons without falling apart. The first one makes $\ce{O2-}$, the second one $\ce{O2^2-}$. Only two more split the molecule into two oxide ions $\ce{O^2-}$. @fig:alm-three-anions shows the three.

::: figure fig:alm-three-anions {fig=i1-05-three-anions-of-oxygen width=1}
What oxygen becomes when it takes one, two or four electrons. With each electron the two atoms move apart, and at last they part. Bond lengths: [@wikipediasuperoxide2026].
:::

| Species | Electrons taken by $\ce{O2}$ | Bond length (Å) | Bond order | Oxidation number of O |
| --- | --: | --: | --: | --: |
| $\ce{O2}$ | 0 | 1.21 | 2 | 0 |
| $\ce{O2-}$, superoxide | 1 | 1.28 | 1½ | −½ |
| $\ce{O2^2-}$, peroxide | 2 | 1.49 | 1 | −1 |
| 2 $\ce{O^2-}$, oxide | 4 | no bond | 0 | −2 |

The new electrons go into orbitals that push the two atoms apart (@fig:mag-o2-ions-lengths). So the bond gets longer and weaker step by step. (The lengths of the two ions are from crystals. P1 has 1.35 Å for the free superoxide ion and 1.45 Å for the bond in hydrogen peroxide. The order is the same.) The metal has nothing to do with it. In all these solids it is $\ce{M+}$.

::: definition def:alm-superoxide (Superoxide) {lean="none: a definition, with nothing to prove"}
A **superoxide** is a salt with the ion $\ce{O2-}$, an oxygen molecule with one electron more. Each oxygen atom has the oxidation number −½. One electron of the ion is without a partner.
:::

So $\ce{CsO2}$ is a salt of one $\ce{Cs+}$ and one $\ce{O2-}$, and it has the pattern of $\ce{NaCl}$ in its formula. The names are close together, and you must read the charge as well as the letters: $\ce{O2-}$ has two atoms and one charge, $\ce{O^2-}$ has one atom and two charges.

## Which way does it fall? {#sec:alm-which-way}

Why does lithium not keep the peroxide, and why does sodium not keep the superoxide? A solid with more oxygen can lose it again:

$$ \ce{M2O2(s) -> M2O(s) + 1/2 O2(g)} $$ {#eq:alm-peroxide}
$$ \ce{2 MO2(s) -> M2O2(s) + O2(g)} $$ {#eq:alm-superoxide}

::: example ex:alm-three-oxides (What the loss costs)
From the enthalpies of formation [@wagman1982; @wagman1968] you get the price of each loss, in kJ for the equation as written.

| Metal | Peroxide to oxide | Superoxide to peroxide |
| --- | --: | --: |
| Li | 36.4 | no number in the table |
| Na | 96.7 | 9.6 |
| K | 132.6 | 75.7 |
| Rb | 133.1 | 85.4 |

For potassium the first is $-361.5 - (-494.1) = \qty{132.6}{kJ/mol}$.

All the numbers are positive, so heat is needed to drive the oxygen out. The larger the metal ion, the more is needed. But the oxygen gas that leaves brings entropy with it. From the entropies in the same tables, sodium peroxide gains 83 J/(mol K) in @eq:alm-peroxide and sodium superoxide 68 in @eq:alm-superoxide. At 25 °C this pays about 25 and 20 kJ/mol. For the other metals the tables have not all the entropies, and we take the same two numbers. One test is possible: potassium superoxide gains 74, and that is close to 68. Compare: 36 for lithium is a near thing, and 9.6 for sodium is too little.
:::

::: figure fig:alm-oxides-map {fig=i1-05-three-oxides-map width=0.95 interactive=oxide-finder}
What it costs to drive oxygen out of the peroxide and out of the superoxide. The two lines show what the entropy of the oxygen pays at 25 °C. A bar that stays under its line means that the solid can fall apart. On the site you choose the metal and the oxide.
:::

@fig:alm-oxides-map tells the story in one look. Sodium superoxide lies under the line. Potassium superoxide is above it. The peroxide of lithium is a little over the line. In the heat of a flame the entropy counts more, the line rises, and the peroxide goes.

Notice what we did *not* say. The table tells which solid can hold on to its oxygen. What a flame makes depends also on how hot it gets, how much oxygen reaches it and how quickly things cool. Sodium shows it. The oxide and the peroxide come out of one fire side by side. The energy sets the limits, and the way chooses within them (@sec:alm-deep-and-fast).

## Large holds large {#sec:alm-large-with-large}

Where does the trend come from? Oxygen itself is the same for all five. What changes is the crystal.

When $\ce{M2O2}$ loses oxygen, a large anion with two charges becomes a small anion with two charges. The lattice gets tighter, and it pays something back. The question is how much, and the short formula from Chapter 2 can answer it (@eq:cyc-kapustinskii).

:::: derivation der:alm-large-with-large (What the smaller anion wins) {lean="none: a sum with the short formula, on paper"}
The lattice enthalpy goes like $1/(r_+ + r_-)$, times a constant $A$ that has the charges and the number of ions in it. Change the anion from the radius $R$ to the smaller radius $r$. The lattice wins
$$ W = \frac{A}{r_+ + r} - \frac{A}{r_+ + R} = \frac{A\,(R - r)}{(r_+ + r)(r_+ + R)}. $$
The numerator is the same for all metals. The denominator grows with $r_+$. So the win is largest beside the smallest cation, and it fades as the cation grows.
::::

::: law law:alm-large-with-large (Large holds large) {lean="none: it follows from the derivation, with its limits in the text"}
A large anion that could turn into a smaller one lasts best in a crystal with a large cation. A small cation wins much from the smaller anion, and a large cation wins little.
:::

The derivation keeps the charge of the anion, as in the loss of a peroxide. When two superoxide ions become one peroxide ion, the charges change as well. The numbers in @ex:alm-three-oxides show the same trend there, and we take it from them and not from the derivation.

::: figure fig:alm-large {fig=i1-05-large-with-large width=1}
The same exchange of anions beside a small and beside a large cation. Both pairs move closer by the same 40 pm. Beside the small cation that is 16 percent of the distance, and beside the large one 11 percent.
:::

Let us try it with numbers. The peroxide ion is no ball, so give it a rough radius, 40 pm larger than that of the oxide ion (177 and 137 pm). Then the short formula says that the lattice wins 401 kJ/mol for lithium, 326 for sodium, 263 for potassium and 242 for rubidium. Between lithium and potassium that is a difference of 138 kJ/mol. The measured difference in @ex:alm-three-oxides is $132.6 - 36.4 = \qty{96}{kJ/mol}$. The direction is right and the size is about right. For a formula with two radii in it, one of them guessed, this is as much as you can ask.

The rule works beyond oxygen. A carbonate that loses carbon dioxide becomes an oxide, and again a large anion turns into a small one. Chapter 6 heats four carbonates on paper, from magnesium to barium. (@exr:alm-short-formula asks you to show the rule for any two pairs of sizes.)

## Where the rule ends {#sec:alm-limits}

- It compares *one* reaction for several metals. It does not say that a large ion prefers a large partner out of all partners. Caesium fluoride is a strong crystal with a small anion.
- It counts energy only. For the entropy you need the line in @fig:alm-oxides-map.
- It treats ions as balls with a charge. Lithium pulls so hard on the clouds of its neighbours that this picture is at its worst there.
- It says what lasts. It does not say what forms first.

## A solid that gives breath {#sec:alm-breath}

A superoxide is a store of oxygen. With carbon dioxide it makes a carbonate and lets oxygen go:

$$ \ce{4 KO2(s) + 2 CO2(g) -> 2 K2CO3(s) + 3 O2(g)} $$ {#eq:alm-breath}

A person breathes out carbon dioxide and needs oxygen, so one solid does both jobs. Sets of this kind have served miners after a fire, and the Soyuz spacecraft and Russian spacesuits have used the substance too [@wikipediapotassiumsuperoxide2026]. @fig:alm-mask shows the loop of the air. One kilogram of the pure solid takes up 0.31 kg of carbon dioxide and gives 0.34 kg of oxygen.

::: figure fig:alm-mask {fig=i1-05-mask-with-superoxide width=0.95}
A breathing set in a mine, as a scheme. The air goes round and never leaves the mask. The canister is closed at the factory, and only trained people use it. The solid reacts violently with water, and it can set fire to things that touch it.
:::

Why potassium, and not the lighter sodium, which would give more oxygen for each gram? The table has one good reason. By its numbers sodium superoxide does not hold its oxygen well enough to lie and wait for an emergency.

::: figure fig:alm-three-formulas {fig=i1-05-check-three-formulas width=0.9}
For the check: four cards with solids, and one of them cannot be right.
:::

::: check chk:three-oxides
1. What is the oxidation number of the metal and of oxygen in each solid of @fig:alm-three-formulas? Which card has a mistake?
2. Compute from the table what it costs to drive all the extra oxygen out of $\ce{KO2}$, down to $\ce{K2O}$. Write the equation for two $\ce{KO2}$.
3. Somebody says: "Potassium makes $\ce{KO2}$ because potassium is more active than sodium." What is missing in this sentence?
4. Francium stands under caesium. Which oxide would you expect? Which part of your answer is a guess?
:::

In all this the size of the ion decided. Water sees it, a crystal sees it. Can a single molecule see it as well? Until the 1960s nobody had made one that could.
