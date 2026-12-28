---
title: Hits Are Rare
---

How often does a particle hit a nucleus? In Paris nearly all of the alpha particles had done nothing. It could not be otherwise, and you can see why with a ruler.

## A dot on a football field {#sec:mkn-dot}

An aluminium atom is about 0.29 nm wide. Its nucleus has a radius of about $1.2\ \mathrm{fm} \times \sqrt[3]{27}$ = 3.6 fm, by the rule that a nucleus with $M$ particles has $M$ times the volume of one. The atom is about 40,000 times as wide as its nucleus.

Make the nucleus as large as a grain of sand, 1 mm. Then the atom is 40 m wide, and the next nucleus lies 40 m away. If you throw a second grain of sand over this field with your eyes closed, it will nearly always miss (@fig:mkn-target).

::: figure fig:mkn-target {fig=p10-10-target-board width=1}
Left: a thin sheet seen by a particle, as a wide board with a few dots. The dots are drawn some thousand times too large, or you would not see them. Right: a hit is a question of area.
:::

The nucleus covers the area of a disc, $\pi r^2$. For aluminium this is $\pi \times (3.6\ \mathrm{fm})^2$ = 41 fm², or $4.1 \times 10^{-25}$ cm². Such numbers are a trouble to write. So there is a unit with a joke in it: the *barn*, b, is $10^{-24}$ cm² [@wikipediabarn2026]. For a particle a large nucleus is as easy to hit as a barn. The disc of aluminium has 0.41 b.

::: example ex:mkn-covered (How much of a sheet is nucleus?)
*The question.* A thin sheet of aluminium is 0.015 mm thick. Which share of its area is covered by nuclei?

*Guess first.* The sheet is some 50,000 atoms thick, so perhaps it is full?

*Work.* A square centimetre of the sheet has a mass of $0.0015\ \mathrm{cm} \times 2.70\ \mathrm{g/cm^3}$ = 4.05 mg. This is $1.50 \times 10^{-4}$ mol, or $9.0 \times 10^{19}$ nuclei. Each one covers $4.1 \times 10^{-25}$ cm². Together they cover
$$ \qty{9.0}{} \times 10^{19} \times \qty{4.1}{} \times 10^{-25}\ \mathrm{cm^2} = \qty{3.7}{} \times 10^{-5}\ \mathrm{cm^2} . $$
This is one part in 27,000 of the square centimetre.

*Look back.* The sheet lets no light through, and it is nearly empty. Light meets the electrons. This is geometry only. Whether a particle that comes near a nucleus does something to it is the next question.
:::

## A size that is not a size {#sec:mkn-not-a-size}

If hits were a matter of discs, you could stop here. But they are not. One kind of nucleus catches a slow neutron many times as often as its disc allows. Another kind hardly ever does. So one keeps the picture of the disc and gives up its size. You count how often a reaction happens, and you ask: how large *would* a disc have to be to be hit so often?

::: definition def:mkn-cross-section (Cross-section) {lean="none: a definition"}
The **nuclear cross-section** $\sigma$ of a nucleus for a certain reaction is the area that gives the measured number of reactions. If $\phi$ particles cross each square centimetre in a second, and $N$ nuclei are in their way, then
$$ R = N \sigma \phi $$ {#eq:mkn-rate}
reactions happen in a second. The unit is the barn, 1 b = $10^{-24}$ cm².
:::

@eq:mkn-rate holds for a thin layer, in which no nucleus stands in the shadow of another one. Test it with the units: a number, times cm², times 1/(cm² s), is a number in each second.

The cross-section belongs to *three* things at once: to the nucleus, to the particle with its speed, and to the reaction. The same nucleus has one cross-section for "a proton comes out" and another one for "a neutron comes out". It is not a property of the nucleus by itself, as its charge is.

Why does the speed matter? There are two stories, and they point in opposite directions (@fig:mkn-size).

- *A neutron has no charge.* Nothing holds it back. The slower it is, the longer it stays near the nucleus, and the more often it is caught. For many nuclei the cross-section grows as one over the speed.
- *An alpha particle and a proton have a positive charge,* like the nucleus. A slow one is pushed away long before it touches. Only a fast one gets near. So the cross-section begins near zero and climbs steeply.

::: figure fig:mkn-size {fig=p10-10-size-that-is-not-a-size width=1}
One nucleus, two visitors. For a neutron without charge the apparent disc shrinks when the speed grows. For a particle with a positive charge there is hardly a disc until it is fast. The grey line is the true disc. The curves are sketches with invented numbers, not data.
:::

This is why the first reactions were made with light elements. Nitrogen has 7 protons and aluminium 13, and an alpha particle from a decay can come near them. The 79 protons of gold throw it back, as you saw in S13.

## Who pays? {#sec:mkn-who-pays}

There is one more reason why a hit can be in vain. In a chemical reaction you ask for $\Delta H$. Here you ask the scale. If the nuclei after the reaction are lighter than those before it, the missing mass has become energy. If they are heavier, somebody has to bring energy: the projectile, with its speed.

We write $Q$ for the energy that is set free by one reaction. With masses in atomic mass units
$$ Q = (m_\text{before} - m_\text{after}) \times \qty{931.494}{}\ \mathrm{MeV/u} . $$ {#eq:mkn-q}
You may put in the masses of whole atoms from the table. The electrons cancel, because the charges on both sides are the same.

::: example ex:mkn-energy-in-and-out (One gives, one takes)
*The question.* Which of these sets energy free: a neutron that meets nitrogen-14 and frees a proton, or an alpha particle that meets aluminium-27 and frees a neutron? The masses are those of the atomic mass evaluation of 2020, as the Live Chart service gives them [@iaealivechart2026].

*Guess first.* You cannot. The masses differ only in the third or fourth decimal place, and this is why one needs a table.

*Work,* in u:

| Reaction | before | after | difference | $Q$, MeV |
| --- | --- | --- | --- | --- |
| ¹⁴N + n → ¹⁴C + p | 14.003074 + 1.008665 | 14.003242 + 1.007825 | +0.000672 | +0.63 |
| ²⁷Al + α → ³⁰P + n | 26.981538 + 4.002603 | 29.978313 + 1.008665 | −0.002837 | −2.64 |

The first reaction gives 0.63 MeV. The second one costs 2.64 MeV.

*Look back.* So nitrogen can be changed by a neutron that hardly moves. Aluminium asks for an alpha particle with a good deal of speed. For one reaction 2.64 MeV is nearly a million times as much as a chemical bond. @fig:mkn-pay sets both beside three others.
:::

::: figure fig:mkn-pay {fig=p10-10-pay-or-gain width=1}
Five reactions of this chapter on one scale of energy, in MeV for one reaction. The steps that go down set energy free. The steps that go up must be paid by the projectile.
:::

A positive $Q$ is a permission and not a promise. You know this from chemistry: paper and air are allowed to burn, and the book in your hand does not. With lithium-7 and a proton $Q$ is +17.3 MeV, and still a slow proton does nothing, because the charges keep the two apart.

::: check chk:mkn-does-it-need-energy
@fig:mkn-check-energy gives the masses for two reactions, before and after.

1. Which of the two sets energy free, and how much?
2. Can a neutron that hardly moves start the other one?
3. Oxygen makes up a fifth of the air. A slow neutron does not turn it into carbon-13. Which row says so?
:::

::: figure fig:mkn-check-energy {fig=p10-10-check-does-it-need-energy width=1}
For @chk:mkn-does-it-need-energy. Masses in atomic mass units.
:::
