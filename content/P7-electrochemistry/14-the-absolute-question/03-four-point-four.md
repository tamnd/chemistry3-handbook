---
title: Four point four
---

Two careful sources, two numbers, and a gap of 0.17 V. That is 16 kJ/mol, and one bad digit does not explain it. Are they perhaps answers to two different questions?

## Skin in or skin out? {#sec:abs-skin-in-or-out}

Look at how the two get at the proton. Through the door with mercury, the solution is a real liquid with a real surface. The electron waits outside of it. So the way in or out goes through the skin, and the step of the skin is inside the number.

A group of an ion and a few water molecules has no such surface. What you get, after the assumption, is the pull of much water around the ion, and the skin is left out. The authors of 2025 say it in this way: take the part of the surface out of the first number, and you get the second kind [@jinnouchi2025].

If both numbers are right, then their difference *is* the skin:
$$ \alpha - \Delta_\mathrm{hyd}G(\ce{H+}) = -\qty{1088.4}{} + \qty{1104.5}{} = \qty{+16.1}{kJ/mol}, \quad\text{or}\quad \qty{+0.17}{eV}. $$ {#eq:abs-skin-of-water}
The proton pays 0.17 eV to cross the skin. So the inside of water lies 0.17 V higher than the space just outside. Give this number its error at once: 8 kJ/mol are 0.08 V, so it is $0.17 \pm 0.08$ V. We used exactly this value in @fig:abs-inside-outside-skin.

Do not be too sure of it. How one cuts the skin away from the rest has been "a topic of debate for years" [@jinnouchi2025]. The measured values that people have published lie between 4.28 and 4.80 V, and older computations between 4.18 and 4.56 V [@jinnouchi2025].

::: figure fig:abs-why-they-differ {fig=p7-14-why-they-differ width=1}
Three sources, and what is inside each of them. Before you compare two absolute numbers, fill in such a table.
:::

Which number should you take? It depends on what you do with it. When an electron leaves the water for empty space, or for a solid whose levels you know against empty space, it must cross the skin. Then take 4.44 V. When you compare ions deep inside two liquids, take the value without a skin, and say so.

From here on we use 4.44 V.

## Two scales, one of them upside down {#sec:abs-two-scales}

Now the number earns its keep. It joins two worlds that grew up apart. Chemists have tables in volts against hydrogen. Physicists who study solids have levels in electronvolts below empty space.

::: derivation der:abs-level-of-a-couple (The level of a couple) {lean="none: two uses of a definition"}
*Start.* A couple has the potential $E$ against the standard hydrogen electrode. By @eq:sit-meter its electrons then lie lower than those of the hydrogen electrode by $eE$.

*The hydrogen electrode.* By @def:abs-absolute-potential its electrons lie $eE_\mathrm{abs}$ below an electron at rest outside.

*Add them.* Call the energy of an electron at rest outside zero. Then the electrons of the couple have the energy
$$ \varepsilon = -e\left(E + E_\mathrm{abs}\right). $$ {#eq:abs-level}

*Read the sign.* A couple with a high potential has a low level. Fluorine pulls electrons down, and sodium offers them from high up.
:::

::: example ex:abs-levels (Seven couples on the new scale)
Add 4.44 to each potential, and put a minus before it. With the potentials from [@wagman1968; @wagman1969]:

| Couple | $E^\circ$, V | level, eV |
| --- | --- | --- |
| $\ce{Na+}$, Na | −2.71 | −1.73 |
| $\ce{Zn^2+}$, Zn | −0.76 | −3.68 |
| $\ce{H+}$, $\ce{H2}$ | 0 | −4.44 |
| $\ce{Cu^2+}$, Cu | +0.34 | −4.78 |
| $\ce{Ag+}$, Ag | +0.80 | −5.24 |
| $\ce{O2}$, $\ce{H2O}$ | +1.23 | −5.67 |
| $\ce{F2}$, $\ce{F-}$ | +2.89 | −7.33 |

*Test.* Zinc and copper are 1.10 eV apart, in both columns.
:::

::: figure fig:abs-two-scales {fig=p7-14-two-scales width=1}
The same couples on two scales. Left, volts against hydrogen, with the large numbers at the bottom. Right, the energy of the electron below empty space. The two rulers have the same divisions, and only their zeros differ. Computed with 4.44 V from [@wagman1968; @wagman1969].
:::

Compare silver with silver. The *couple* silver has the level −5.24 eV. The *metal* silver has a work function between 4.26 and 4.74 eV. Is this a contradiction? No. The couple is silver together with its ions at 1 mol/L in water, and these ions have a hand in it. A piece of metal in empty space has no ions near it.

What happens when the metal comes into its solution? Electrons and ions cross until the metal has the level of the couple. For that the potential of the whole metal shifts, by a few electrons for each hundred atoms of its face (@sec:sit-few-electrons). So *in* a solution a metal has no level of its own any more. The couple sets it.

::: figure fig:abs-metal-and-couple-level {fig=p7-14-metal-and-couple-level width=1}
A metal and a couple. Left: apart, each with its own level. Right: after they touched. Some electrons went down to the couple, the metal became positive, and all its levels moved together until the two were equal. An invented pair.
:::

## A solid beside a couple {#sec:abs-a-solid-beside}

In a metal the levels are filled up to an edge, and just above the edge there are empty ones. In a [semiconductor]{.idx} such as silicon there is a gap between the full levels and the empty ones. The top of the full ones and the bottom of the empty ones are its two edges. Volume P19 tells you why. Here we take the two numbers from a table: in silicon the empty levels begin 4.05 eV below empty space [@wikipediaworkfunction2026], and the gap is 1.12 eV [@wikipediasilicon2026].

Light lifts an electron over the gap. Then the solid has an electron high up that it can give away, and a hole low down that takes one. Can silicon in the sun split water? You can now read a first answer from a ruler.

::: figure fig:abs-slide-the-solid {fig=p7-14-slide-the-solid width=1}
Silicon beside the two couples of water, in acid of 1 mol/L. Left: with the levels that silicon has in empty space. Its electrons can go down to $\ce{H+}$, and its holes lie above the level of water. Middle and right: the same solid when its face has a step of 0.6 V more, in both directions. Computed from [@wikipediaworkfunction2026; @wikipediasilicon2026; @wagman1968].
:::

::: example ex:abs-silicon-and-water (Silicon in the sun)
*The electron.* It waits at −4.05 eV. The couple $\ce{H+}$, $\ce{H2}$ has −4.44 eV. That is 0.39 eV lower, so the electron can go there. Silicon can make hydrogen, if nothing else is in the way.

*The hole.* It lies at $-4.05 - 1.12 = \qty{-5.17}{eV}$. The electrons of water, with oxygen at 1 bar, lie at −5.67 eV. To fill the hole one of them must *climb* 0.50 eV. It does not go by itself.

*The answer.* Silicon by itself cannot split water. Its gap of 1.12 eV is even smaller than the distance of 1.23 eV between the two couples. No shift can cure that.
:::

Now the honest part. We put the levels that silicon has in empty space beside a couple in water. But silicon in water has another face. Water molecules turn toward it, and $\ce{H+}$ and $\ce{OH-}$ sit down on it. This adds a step, and the step moves both edges together. In @fig:abs-slide-the-solid you see what 0.6 V would do. Down, it turns the "yes" for hydrogen into a "no", and the "no" for oxygen into a "yes". It never gives both. How large the step is, only a measurement in water can tell. So a ruler with 4.44 V tells you which solids deserve a test. It does not replace the test. And a level that fits says only that something *may* happen, never how fast (Chapter 7).

## An electron in water, with no atom {#sec:abs-electron-in-water}

There is one couple that touches our question directly: an electron that sits in water, with no atom at all. You met it as the blue guest of Volume I1 (@sec:alm-in-water). In water it lives for less than a thousandth of a second. Its potential is −2.88 V [@wikipediasolvatedelectron2026]. So its level is
$$ -(-\qty{2.88}{} + \qty{4.44}{}) = \qty{-1.56}{eV}. $$
That is not deep. The electron in water lies a little higher than the electrons of sodium.

Then take light and pull it out. That was done with a thin jet of water in an empty chamber. The price is not 1.56 but $3.7 \pm 0.1$ eV [@luckhaus2017]. More than twice as much! Who is wrong?

::: figure fig:abs-electron-in-water {fig=p7-14-electron-in-water width=1}
Two ways out of the water. Left: the electron sits in a hole, and the molecules point their hydrogen at it. Middle: light takes it out at once, and the molecules still stand as before. Right: a slow way, on which the water turns back in time. Only the slow way belongs to a potential.
:::

Nobody is wrong. The water molecules around the electron have turned their hydrogen toward it. Light takes the electron away so fast that they have no time to turn back. It leaves behind a hole of turned water, and the light has paid for this as well: about 2.1 eV. Afterward the water relaxes and gets a little warmer.

A potential belongs to the slow way, on which everything stays at rest at each moment. Light measures the fast way. For a metal the two are the same, because the atoms of silver hardly notice one missing electron. For anything in water they are not. So before you put a number from light on the ruler of @fig:abs-two-scales, ask: did the water have time?

::: figure fig:abs-check-can-it-reduce {fig=p7-14-check-can-it-reduce width=1}
For questions 2 and 3. Three invented solids beside the couples of hydrogen and copper. The bars show the full levels below and the empty ones above, and between them the gap.
:::

::: check chk:four-point-four
1. A paper gives a level of −4.9 eV below empty space. What is this in volts against hydrogen?
2. In @fig:abs-check-can-it-reduce light lifts electrons over the gap. Which solids can give them to $\ce{H+}$, and which only to $\ce{Cu^2+}$?
3. Which of the three can take electrons from hydrogen gas in the dark?
4. The number 4.44 V has its skin inside. Which two things lie on the two sides of this skin?
:::
