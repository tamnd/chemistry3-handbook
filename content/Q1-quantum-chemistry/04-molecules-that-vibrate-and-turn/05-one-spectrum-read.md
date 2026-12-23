---
title: One spectrum, read
---

A beam of radio waves goes through a closed tube with carbon monoxide, and its frequency changes slowly. Most of the time nothing happens. At 115,271.2018 MHz the gas takes some of the wave in. The next line comes at 230,538.0000 MHz and the next at 345,795.9899 MHz (@fig:vib-equal-steps-of-co). The numbers are from a public catalog [@jplco2026]. Look at the steps before you go on. What do you notice?

::: figure fig:vib-equal-steps-of-co {fig=q1-04-equal-steps-of-co width=1}
The first eight lines of $\ce{CO}$ in the radio and far infrared. Each line belongs to one step up the ladder of the turning molecule. The heights are the strengths of the lines at 300 K, computed. Data for the places: [@jplco2026].
:::

The steps are equal, nearly: 115,267 and 115,258 MHz. The lines stand like the posts of a fence.

## Why equal steps? {#sec:vib-fence}

One rule is missing. Light can turn a molecule only if one end is more positive than the other, as in $\ce{CO}$. And one photon changes $J$ by *one*. The photon brings one packet of angular momentum with it, and volume P5 shows how this makes the rule.

So the lines belong to the steps of the ladder, from $J$ to $J + 1$. Their energies are the differences of @eq:vib-rotor-levels:
$$ h\nu = \frac{\hbar^2}{2I}\bigl[(J+1)(J+2) - J(J+1)\bigr] = \frac{\hbar^2}{2I}\,2(J+1) . $$ {#eq:vib-lines}
With $J$ = 0, 1, 2 this is 2, 4, 6 and so on, times the same constant. *Growing steps of the ladder give equal steps in the spectrum.* The distance between two posts is the first frequency, and it holds the moment of inertia:
$$ I = \frac{\hbar}{2\pi\nu_1} . $$ {#eq:vib-inertia-from-line}

::: example ex:vib-co-from-a-line (A bond length from one number)
Put the first line of $\ce{CO}$ into @eq:vib-inertia-from-line:
$$ I = \frac{\const[5]{hbar}}{2\pi \times \qty{1.152712e11}{1/s}} = \qty{1.4560e-46}{kg.m^2}. $$
The reduced mass is $\qty{1.13850e-26}{kg}$, so
$$ R = \sqrt{\frac{I}{m_\mathrm{r}}} = \sqrt{\frac{\qty{1.4560e-46}{kg.m^2}}{\qty{1.13850e-26}{kg}}} = \qty{1.1309e-10}{m}. $$
The bond in carbon monoxide is 113.09 pm long.
:::

Look at what this measurement needed (@fig:vib-step-to-length). Nobody saw an atom. Somebody read a dial in megahertz, looked up two masses, and has a distance inside a molecule to four digits.

::: figure fig:vib-step-to-length {fig=q1-04-step-to-length width=1}
From a step in the spectrum to the moment of inertia, and from there with two masses to the length.
:::

The table of the WebBook has 112.83 pm. Who is wrong? Nobody. The table gives the lowest point of the valley. Our number belongs to a real molecule in its lowest state, and there the bond shakes over 3.4 pm to each side. The outer side of the valley is flatter, so on average the atoms stand a little farther apart, here by 0.26 pm. You have seen the zero-point motion in a radio line.

## The fence is not perfect {#sec:vib-stretch}

A rigid molecule would have the lines at exactly 1, 2, 3 times the first one. So divide each frequency by $J + 1$. The answers should all be the same (@fig:vib-frequency-over-number).

::: figure fig:vib-frequency-over-number {fig=q1-04-frequency-over-number width=0.95}
Each frequency divided by $J + 1$. On this scale a rigid molecule gives one flat line. The real values fall by 4 parts in 10,000 from the first line to the eighth.
:::

They fall, by a tiny amount and in perfect order: 115,271.2, then 115,269.0, 115,265.3, down to 115,225.0 MHz. The molecule is not rigid. When it turns faster, the two atoms pull outward, and the bond gives way like the spring that it is. A longer bond has closer levels.

::: derivation der:vib-stretch (How much does the bond give way?)
A mass $m_\mathrm{r}$ that turns with the angular momentum $L$ at the distance $R$ needs the inward force $L^2/(m_\mathrm{r}R^3)$. The spring gives it when it is longer by $L^2/(m_\mathrm{r}R^3k_\mathrm{f})$. A spring that a force $F$ stretches gives way and lowers the energy of the whole by $F^2/(2k_\mathrm{f})$. With $L^2 = \hbar^2J(J+1)$ the levels become
$$ E_J = \frac{\hbar^2}{2I}\,J(J+1) - hD\,J^2(J+1)^2, \qquad hD = \frac{\hbar^4}{2m_\mathrm{r}^2R^6k_\mathrm{f}} . $$ {#eq:vib-stretch}
The step from $J$ to $J + 1$, divided by $J + 1$, is then
$$ \frac{\nu}{J+1} = 2B - 4D\,(J+1)^2, \qquad B = \frac{\hbar^2}{2Ih} . $$ {#eq:vib-stretch-line}
So the values must lie on a straight line against $(J+1)^2$.
:::

They do (@fig:vib-stretch-in-the-turn). None of the eight points lies more than 0.001 MHz from the line, and the numbers are 100 million times as large as that. The slope gives $D = 0.1835$ MHz.

::: figure fig:vib-stretch-in-the-turn {fig=q1-04-stretch-in-the-turn width=0.95}
The same values against $(J+1)^2$. They lie on a straight line. Its start gives the length of the bond, and its slope tells how stiff the bond is.
:::

And now the two halves of this chapter meet. The slope knows the force constant. @eq:vib-stretch gives $k_\mathrm{f} = 1{,}880$ N/m from radio lines, where nothing shakes. The infrared lines of the shaking give 1,902 N/m. Two different experiments, two different motions, and one spring.

::: check chk:vib-spectrum
1. The first line of a molecule is at 60 GHz. Where are the second and the fifth, if it is rigid?
2. Replace carbon-12 in $\ce{CO}$ by carbon-13. Do the lines move to higher or to lower frequencies, and what happens to the length of the bond?
3. @fig:vib-check-read-co has the spectrum of another gas. Read the step. Is the moment of inertia larger or smaller than that of $\ce{CO}$?
:::

::: figure fig:vib-check-read-co {fig=q1-04-check-read-co width=0.95}
For the third question. The first lines of a second gas, computed from its constants [@huberherzberg2026]. The scale is not the one of @fig:vib-equal-steps-of-co.
:::

So one ladder has equal steps, and the other one has equal differences of steps. Both came out of the same equation, one from a valley and one from a ball. In Chapter 5 the electron of hydrogen has a valley *and* a ball, and you will need both parts again.
