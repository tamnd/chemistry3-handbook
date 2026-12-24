---
title: Twice as heavy
---

A lamp filled with hydrogen shines pink. Send its light through a good spectrograph, and one of the lines is red, at 656.28 nm. You know it from P1 (@ex:lin-balmer). Now look closer, much closer. Beside the strong red line stands a second one, thousands of times weaker. It lies 0.18 nm to the side. No other element is in the lamp. Who makes the weak line?

## A line where it should be {#sec:hyd-urey}

In 1931 Harold Urey and George Murphy at Columbia University in New York looked for such lines, and they did not look at random. They had computed where the lines must stand if a second kind of hydrogen exists, with a nucleus twice as heavy [@wikipediaharoldurey2026].

Why does the mass of the nucleus matter for light? The electron and the nucleus move around their common centre, as a child and an adult do who hold hands and spin. The heavier the adult, the less he moves. With a heavier nucleus the electron is held a tiny bit better, all levels lie a little lower, and each line moves to shorter waves. For the red line the shift is 0.179 nm, about one part in 3700. @fig:hyd-urey-lines draws it to scale.

::: figure fig:hyd-urey-lines {fig=i1-04-urey-lines width=1}
The red line of hydrogen under a strong lens. The weak companion lies 0.18 nm to the side of the shorter waves. In natural hydrogen it is thousands of times weaker than the main line, so it is drawn too strong here. Places computed for this book from the masses.
:::

The companion was there, but faint. The first sample was no better than common hydrogen. So Ferdinand Brickwedde in Washington let liquid hydrogen boil away, until only a small rest was left. The heavy kind boils a little less easily and stays behind. In this rest the weak lines were seven times as strong, and they stood where the computation had put them. The paper came out in 1932 [@urey1932], and Urey received the Nobel Prize in 1934.

The new atom has one proton and one neutron. It is called *deuterium*, after the Greek word for the second, and it is written $\ce{^2H}$ or D. In nature 156 of a million hydrogen atoms are of this kind, one in 6420 [@wikipediadeuterium2026]. @fig:hyd-three-hydrogens has all three hydrogens. The third one, *tritium*, is radioactive.

::: figure fig:hyd-three-hydrogens {fig=i1-04-three-hydrogens width=1}
Three kinds of hydrogen. All have one proton and one electron. They differ in the number of neutrons, and this makes the mass two and three times as large. Data: [@wikipediadeuterium2026; @wikipediatritium2026].
:::

::: misconception mis:hyd-isotope-is-an-element (Deuterium is hydrogen)
Somebody says: "Deuterium has its own name and its own letter, so it is an element of its own. The normal hydrogen is the one without a neutron."

An element is counted by its protons, and here all three have one. No other element has such names for its isotopes today, and this makes hydrogen a trap. The second sentence hides a common idea. In written tests with 3074 students, some set a "standard atom" apart from the isotopes, as if isotopes were deviations [@schmidt2003]. (We read the short summary only.) But the light hydrogen is an isotope too. It is the most frequent one, and that is all (@sec:hyd-urey).
:::

## Water that sinks in water {#sec:hyd-heavy-water}

Put two atoms of deuterium on an oxygen, and you have *heavy water*, $\ce{D2O}$. It looks like water. A mole of it weighs 20.03 g and not 18.02 g. A mole of both fills nearly the same room, so a litre is 11 percent heavier.

Its ice is heavier than liquid common water. A cube of it goes to the bottom of a glass, as in @fig:hyd-heavy-ice. If the water is ice-cold, the cube does not even melt, because it needs 3.8 °C for that [@wikipediaheavywater2026].

::: figure fig:hyd-heavy-ice {fig=i1-04-heavy-ice-sinks width=0.8}
Two cubes in ice-cold water. The common one swims, the heavy one lies on the ground. A drawing, not a photograph.
:::

The weight follows from the neutrons. The melting point does not. For that you must know how tightly the molecules hold each other, and there the mass comes in by a side door. The next step shows this door. The data lab at the end of the chapter has six properties of both waters, and you sort them.

## The smallest shake {#sec:hyd-smallest-shake}

Two atoms in a molecule sit in a valley of energy (@sec:bon-two-numbers). The electrons make this valley. For $\ce{H2}$ and $\ce{D2}$ the electrons are the same, and the charges of the nuclei too. So both have one and the same valley, with the same depth and the same place of the lowest point, 74 pm.

But then breaking them should cost the same. It does not. The table gives 435.9 kJ/mol for $\ce{H2}$ and 443.3 for $\ce{D2}$ [@wagman1982].

::: figure fig:hyd-one-spring {fig=i1-04-one-spring-two-masses width=1 interactive=weigh-the-shake}
One valley and two molecules. Each one stands above the bottom by its smallest shake. The light one stands higher, so its way out is shorter. Energies for 0 K, computed from measured vibrations [@huberherzberg2026].
:::

@fig:hyd-one-spring has the reason. No molecule can lie still at the bottom of its valley. Even at the lowest temperature the two atoms keep on shaking a little, and this takes energy. We call it the *smallest shake*. Its proper name is zero-point energy, and volume Q1 shows where it comes from. Here we take it as a measured fact.

How large is it? Think of two balls on a spring. A stiff spring makes them swing fast, and heavy balls swing slowly. For two equal atoms with the mass $m$ and the stiffness $k$ the frequency is $\nu = \frac{1}{2\pi}\sqrt{2k/m}$, and the smallest shake is half a packet of this frequency:
$$ E_\text{shake} = \tfrac12 h\nu = \frac{h}{4\pi}\sqrt{\frac{2k}{m}}. $$ {#eq:hyd-shake}

The spring is the same for both molecules, because it is the shape of the valley. Only $m$ differs. Twice the mass gives a shake that is smaller by a factor of $\sqrt2$.

::: example ex:hyd-heavy (How much tighter is the heavy one held?)
From its vibration, $\ce{H2}$ has a smallest shake of 25.96 kJ/mol [@huberherzberg2026]. What do we expect for $\ce{D2}$?

By @eq:hyd-shake it is $25.96/\sqrt2 = \qty{18.4}{kJ/mol}$. Measured is 18.45. The spring is not perfect, and the forecast is still good.

The valley is 458.0 kJ/mol deep for both. The way out from the shake is
$$ \qty{458.0}{} - \qty{26.0}{} = \qty{432.0}{kJ/mol} \quad\text{for } \ce{H2}, \qquad \qty{458.0}{} - \qty{18.5}{} = \qty{439.5}{kJ/mol} \quad\text{for } \ce{D2}. $$
The heavy molecule is held 7.5 kJ/mol tighter at 0 K. At 25 °C the table gives $443.3 - 435.9 = \qty{7.4}{kJ/mol}$. The difference comes from the mass and from nothing else.
:::

So the electrons are the same, and the bond energy is not. That holds for every bond to hydrogen. An O−D bond is a little harder to break than O−H, and C−D a little harder than C−H. The heavy waters hold together a bit better too, and that is the side door to the higher melting point. For other elements the effect is tiny. A carbon atom of mass 13 is only 8 percent heavier than one of mass 12. Hydrogen is the only element where one neutron doubles the atom.

Chemists use this. If a reaction becomes several times slower when H is replaced by D, that bond breaks in the slow step. A small change can also come from a bond close by. Living cells notice the difference as well. In pure heavy water, seeds of tobacco do not sprout [@wikipediaheavywater2026]. The formulas are the same, and the speeds are not.

::: figure fig:hyd-check-same-chemistry {fig=i1-04-check-same-chemistry width=0.95}
For the check: four numbers for H₂ and D₂. Some pairs are equal and some are not. Data: [@huberherzberg2026; @wagman1982].
:::

::: check chk:twice-as-heavy
1. In @fig:hyd-check-same-chemistry, which pairs are equal? What do they have in common?
2. $\ce{HD}$ has a smallest shake of 22.5 kJ/mol. How much does it cost to break it at 0 K?
3. Why does the line of deuterium stand at shorter waves and not at longer ones?
4. Would you expect the same large effect between $\ce{^{35}Cl2}$ and $\ce{^{37}Cl2}$?
:::

Two neutrons, one for each nucleus, change the price of a bond by less than 2 percent. The last section is about a larger price. Where does the hydrogen of the world come from, and what does it cost?
