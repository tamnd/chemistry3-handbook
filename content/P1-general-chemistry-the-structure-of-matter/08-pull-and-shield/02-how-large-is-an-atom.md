---
title: How large is an atom?
---

Think of two blocks of metal behind glass, one mole of sodium and one mole of potassium. (In a laboratory they lie under oil, because both can catch fire when they meet water.) The number of atoms is the same. The block of sodium has 24 cm³ and the block of potassium has 45 cm³, nearly twice as much [@pubchem2026]. @fig:pul-three-views-size shows both. The atom with eight protons and eight electrons more takes much more room, although the pull on its outer electron is about the same. You know why: this electron is one level farther out.

::: figure fig:pul-three-views-size {fig=p1-08-three-views-size width=1}
One mole of sodium and one mole of potassium. The cubes are to one scale, and so are the atoms in the middle. The effective charges come from the rules of Slater.
:::

You can even find the room for a single atom. Divide 23.7 cm³ by the number of atoms in a mole, \const[4]{N_A}. Each sodium atom has a box of its own with a side of 340 pm. For potassium the side is 423 pm. But a box is not yet the size of the thing in it. Where does an atom end?

## A cloud has no edge {#sec:pul-no-edge}

It does not end. Chapter 6 shows the electron as a cloud, and the cloud gets thinner and thinner with no last point. @fig:pul-no-edge follows the density of two atoms outward. The scale has a step of ten at each mark, and on such a scale the zero lies infinitely far down. No curve ever gets there.

::: figure fig:pul-no-edge {fig=p1-08-no-edge width=1}
How many electrons a small cube with a side of 100 pm would hold, at the distance $r$ from the nucleus. The curve of hydrogen is exact, and the one of sodium is computed with the rules of Slater. The upper line is the limit of Rahm and co-authors.
:::

So a radius needs a rule that says where to stop. One group of chemists stops where a cube with a side of 100 pm holds 0.0067 of an electron [@rahm2016]. By this rule a hydrogen atom has a radius of 152 pm. Stop at one tenth of this density, and the same atom has 213 pm. Both are correct answers, and they answer two different questions.

## Three ways to measure half a distance {#sec:pul-three-radii}

Most tables take another way. Nuclei are small and sharp, and the distance between two of them can be measured well. Take two atoms of the same kind and give half of the distance to each. @fig:pul-three-kinds-of-radius shows three cases.

::: definition def:pul-atomic-radius (Atomic radius) {lean="none: a name for a measured length"}
The **atomic radius** is a length that stands for the size of an atom, and it always goes with a rule. The usual rules take half the distance between two equal atoms:

- the [covalent radius]{.idx}, when the two are joined by a bond in a molecule;
- the [metallic radius]{.idx}, when they are neighbours in a metal;
- the [van der Waals radius]{.idx}, when they lie side by side and are not bonded.
:::

::: figure fig:pul-three-kinds-of-radius {fig=p1-08-three-kinds-of-radius width=1}
Half a distance, in picometres, for three cases. All discs are to one scale. In the molecule the two clouds run into each other.
:::

The rule matters. The two nuclei in a molecule of $\ce{Cl2}$ are 198.8 pm apart [@linstrom2026]. That gives 99 pm for each. Two chlorine atoms of *different* molecules stay farther away, and there the radius comes out as 175 pm [@pubchem2026]. It is the same kind of atom. In a bond the two clouds overlap, and side by side they do not.

A table of covalent radii is an average over many molecules, so it need not agree with one of them. For chlorine it has 102 pm, with a spread of 4 pm [@cordero2008]. When you compare two atoms, take both numbers from the same table.

## Two rules for the order {#sec:pul-order-of-sizes}

Now use one table for all atoms. @fig:pul-radii-against-z has the covalent radii from hydrogen to calcium. You see the teeth of a saw. Along a row the atoms get smaller, although each has one electron more than the last. Then a new row begins, and the radius jumps.

::: figure fig:pul-radii-against-z {fig=p1-08-radii-against-z width=1}
Covalent radii [@cordero2008]. The dashed lines are the jumps from one row to the next.
:::

Pull and shield explain both parts.

- *Along a row.* The new electron goes into the same shell and hides only about a third of a proton. The pull that is left grows by 0.65 at each step, and the whole shell is drawn in.
- *Down a column.* The outer electron is in a new shell with a larger $n$. The pull that is left is about the same, because the inner shells hide what was added.

You can put numbers on this. For a cloud around the charge $Z_\mathrm{eff}$ the densest shell lies near
$$ r \approx \qty{53}{pm} \times \frac{n^2}{Z_\mathrm{eff}}, $$ {#eq:pul-radius}
as in the hydrogen atom, where Chapter 6 finds 53 pm. With the rules of Slater this gives 163 pm for lithium and 41 pm for fluorine. The table says 128 and 57. The estimate exaggerates, but the direction is right, and so is the size of the effect within about a third. For $n = 4$ it fails: it gives 385 pm for potassium, nearly twice too much. Use it for an order, never for a value. @fig:pul-sizes-to-scale shows the order in the main groups of the first four rows.

::: figure fig:pul-sizes-to-scale {fig=p1-08-sizes-to-scale width=1}
The covalent radii of the main groups in the first four rows, in picometres, as discs to one scale.
:::

::: pitfall
More electrons do not make a larger atom. Compare lithium, which has 3 electrons and 128 pm, with neon, which has 10 electrons and 58 pm. Look at the shell first and at the pull that is left second. Do not look at the number of electrons.
:::

Two warnings belong to these numbers. The rare gases hardly ever form bonds, so their covalent radii rest on little evidence, and the small rises from fluorine to neon and from chlorine to argon mean nothing. And look at gallium.

## A step that is missing {#sec:pul-gallium}

Aluminium has 121 pm. Gallium stands below it, a whole shell farther out, and it has 122 pm. In the first column the same step, from sodium to potassium, is 37 pm. @fig:pul-gallium-surprise shows the two columns.

::: figure fig:pul-gallium-surprise {fig=p1-08-gallium-surprise width=0.8}
Covalent radii down the groups 1 and 13 [@cordero2008]. In group 13 one step is missing.
:::

Between calcium and gallium the table makes its detour through the ten metals from scandium to zinc. Ten protons go into the nucleus, and ten electrons go into 3d. This is the shell below the outer one, and by the rules each electron in it hides 0.85 of a proton. So each of the ten steps leaves 0.15, and together they leave 1.5. The outer electrons of gallium sit in $n = 4$, but they feel $Z_\mathrm{eff} = 5.00$. In aluminium it is 3.50. The stronger pull takes back what the larger shell gave.

## Ions {#sec:pul-ions}

What happens to the size when an atom loses or gains an electron? For ions there is no molecule to cut in half. There are crystals. In rock salt a sodium ion touches six chloride ions, and X-rays give the distance between the nuclei. But the distance is a *sum* of two radii, and a sum does not tell you its parts.

::: derivation der:pul-ionic-radii (Radii of ions from crystals) {lean="none: arithmetic with measured lengths"}
Four crystals have the same form, and the distances of their neighbours are measured [@swanson1953a; @swanson1953]:

| Crystal | Distance |
| --- | --- |
| $\ce{NaF}$ | 231.7 pm |
| $\ce{KF}$ | 267.4 pm |
| $\ce{NaCl}$ | 282.0 pm |
| $\ce{KCl}$ | 314.7 pm |

*Do radii add at all?* Change sodium into potassium. In the fluorides the distance grows by 35.7 pm, and in the chlorides by 32.7 pm. If each ion had a fixed radius, the two numbers would be equal. They nearly are, as @fig:pul-radii-that-add shows.

*One agreement.* Differences do not fix the parts. Somebody has to choose one radius, and a common choice is 133 pm for $\ce{F-}$ [@libretexts2026b]. Then the rest follows:

- $\ce{Na+}$: $231.7 - 133 = 99$ pm;
- $\ce{K+}$: $267.4 - 133 = 134$ pm;
- $\ce{Cl-}$: $314.7 - 134.4 = 180$ pm.

*A test.* Rock salt was not used yet. The radii foretell $98.7 + 180.3 = 279.0$ pm, and the measured distance is 282.0 pm. For this crystal the rule is good to about one percent.
:::

::: figure fig:pul-radii-that-add {fig=p1-08-radii-that-add width=1}
Neighbours in four crystals, to one scale. The numbers are the measured distances between the nuclei in picometres [@swanson1953a; @swanson1953]. The larger ion $\ce{K+}$ adds nearly the same length beside $\ce{F-}$ and beside $\ce{Cl-}$.
:::

Another choice for $\ce{F-}$ would move all the positive ions one way and all the negative ones the other way. Tables of ionic radii differ for this reason, so never mix two of them. The sums stay the same.

Now compare each ion with its atom, but like with like. @fig:pul-ion-against-atom puts atoms that are not in a molecule beside ions that are not in a molecule.

::: figure fig:pul-ion-against-atom {fig=p1-08-ion-against-atom width=1}
Radii in picometres, to one scale. The dashed ring in the chlorine atom is its covalent radius, 102 pm.
:::

Sodium shrinks from 186 to 99 pm. The only electron of its third shell has gone, and the two shells that remain are held by a much larger part of the nucleus: by the rules of Slater 6.85 of 11 protons, where the lost electron had 2.20. Chlorine hardly changes. The new electron finds room in a shell that was there before, and all eight push each other a little more. You may read elsewhere that chlorine doubles its size when it becomes an ion. That sentence compares 102 pm in a bond with 180 pm outside one. The change of the rule makes most of the difference.

## Ten electrons, four nuclei {#sec:pul-same-electrons}

Now you can check your prediction from the start of the chapter.

::: example ex:pul-same-electrons (Four ions with ten electrons)
$\ce{O^2-}$, $\ce{F-}$, $\ce{Na+}$ and $\ce{Mg^2+}$ all have the configuration 1s²2s²2p⁶. @fig:pul-ions-same-electrons shows them. For an electron in the outer shell the others hide the same amount in each of them:
$$ \sigma = 7 \times \qty{0.35}{} + 2 \times \qty{0.85}{} = \qty{4.15}{}. $$

Only the nucleus is different. With 8, 9, 11 and 12 protons the pull that is left is 3.85, 4.85, 6.85 and 7.85. The shell is the same, so the strongest pull makes the smallest ion. The order from large to small is
$$ \ce{O^2-} > \ce{F-} > \ce{Na+} > \ce{Mg^2+}. $$

The crystals agree. The radii are 140, 133, 99 and 71 pm, the first one by agreement and the last one from magnesium oxide in the same way as before.
:::

::: figure fig:pul-ions-same-electrons {fig=p1-08-ions-same-electrons width=1}
Four ions with ten electrons each, to one scale. Only the number of protons changes.
:::

A neon atom has $Z_\mathrm{eff} = 5.85$, so its cloud belongs between $\ce{F-}$ and $\ce{Na+}$. No crystal gives a number for it on this scale, because neon forms no ions. The order of your prediction is then $\ce{F-}$, $\ce{Ne}$, $\ce{Na+}$, with $\ce{F-}$ the largest. If you said that ten electrons always need the same room, you counted the electrons and forgot the nucleus.

The rule for a row and the rule for a column cover most of the table, but not all of it. Among the metals in the middle the radii change little and not always in one direction. When one atom lies to the right of the other and also below it, the two rules point in opposite directions, and only a table can decide.

::: check chk:how-large-is-an-atom
1. A web page says that the radius of a hydrogen atom is 53 pm, a second says 31 pm and a third 120 pm. Can all three be right?
2. Put in the order of size, from small to large: $\ce{K}$, $\ce{F}$, $\ce{Mg}$, $\ce{Li}$, $\ce{O}$. Which pair do the two rules not settle?
3. Why is $\ce{K+}$ so much smaller than a potassium atom?
4. Put $\ce{S^2-}$, $\ce{K+}$ and $\ce{Cl-}$ in the order of size and give the reason in one sentence.
5. Somebody chooses 140 pm for $\ce{F-}$ and not 133 pm. What do $\ce{Na+}$ and $\ce{Cl-}$ become, and what becomes of the foretold distance in rock salt?
:::
