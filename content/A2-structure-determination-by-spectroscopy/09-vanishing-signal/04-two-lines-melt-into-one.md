---
title: Two Lines Melt into One
---

## A door that turns {#sec:exh-door}

Look at a turning door with one white and one black wing. Turn it slowly, and you see white, black, white, black. Turn it fast, and you see a grey door. No wing is grey. Your eye needs some time for one picture, and if the wings change places within this time, you get the mean.

::: figure fig:exh-door {fig=a2-09-turning-door width=1}
One door, two exposures. The camera with a short exposure (left) catches a wing. The camera with a long exposure (right) sees a grey disc. The speed of the door is the same in both. A drawing from above.
:::

Two things decide what you see, and not one: how fast the door turns, and how long your exposure is. A proton in two places is such a door. The instrument is the camera. What is its exposure?

Say that a proton stands at place A, and its signal has the frequency $\nu_\mathrm{A}$. At place B it has $\nu_\mathrm{B}$. The two differ by $\Delta\nu$ hertz. To tell them apart, the instrument must hear how one of them gets ahead of the other, and for this it needs about one beat, a time of $1/\Delta\nu$. For 50 Hz these are 20 ms. If the proton changes its place many times within a beat, nobody can say which one it has.

*The exposure is given by the distance of the two lines.* Lines that stand far apart are a fast camera. Lines that stand close together are a slow one.

## Slow, middle, fast {#sec:exh-slow-middle-fast}

@fig:exh-five shows what a computer finds when it lets a proton jump between two equal places, more and more often.

::: figure fig:exh-five {fig=a2-09-slow-middle-fast width=1}
Two places, 60 Hz apart, and a proton that spends half of its time in each. The rate of the jump grows from the top to the bottom. Computed with the equations of Gutowsky and Holm for lines that are 1 Hz wide without any jump. The curves are drawn to the same height, so compare only their forms.
:::

- *Slow*, 5 per second: two sharp lines at the two places. Each is broader than before.
- *Faster*, 40 per second: the lines grow broad, and they lean to each other.
- *The melting point*, 133 per second: the valley between them is gone. There is one flat hill.
- *Fast*, 1000 per second: one line in the middle, still broad.
- *Faster still*, 20,000 per second: one sharp line in the middle, at a place where no proton ever stands.

::: definition def:exh-coalescence (Coalescence) {lean="none: a definition, with nothing to prove"}
Two signals show **coalescence** when their places are exchanged just so fast that the valley between them disappears and one hill is left. The temperature at which this happens is the coalescence temperature.
:::

In this book we also say that the two lines *melt*. On the web page you can turn the rate yourself.

::: figure fig:exh-slider {fig=a2-09-rate-slider interactive=exh-rate-slider width=1}
You choose the rate and the distance of the lines. The picture shows the signal, and the numbers say how often the proton jumps, how long it stays, and what you get when you divide the rate by the distance. First guess: at which rate do lines melt that stand 120 Hz apart? Then find the melting point of other pairs, and compare the last number.
:::

For two places with equal shares there is a rule for the rate at the melting point.

::: law law:exh-melting-rate (The rate at the melting point) {lean="none: a property of a line shape, proved in volume P15"}
Two equal signals without a coupling between them, which stand $\Delta\nu$ hertz apart, melt when the rate constant of the exchange is
$$ k_\mathrm{c} = \frac{\pi\,\Delta\nu}{\sqrt{2}} \approx \qty{2.22}{}\,\Delta\nu. $$ {#eq:exh-melting-rate}
Here $k$ is the rate at which one place is left, and the lines must be narrow against $\Delta\nu$.
:::

Gutowsky and Holm wrote this down in 1956, in a paper on the same molecule that you were asked about before the chapter began [@gutowsky1956]. The proof belongs to volume P15. @fig:exh-five lets you test it: at 133 per second there is no valley, and $2.22 \times 60 = 133$.

::: example ex:exh-melting (From a distance to a time)
Two lines stand 60 Hz apart in the cold. In the warm tube they are just one hill. How long does a proton stay at one place?

*Rate.* $k_\mathrm{c} = \pi \times 60 / \sqrt{2} = \qty{133}{1/s}$.

*Time.* $1/133 = \qty{7.5}{ms}$, on average.

*Is it reasonable?* One beat of 60 Hz takes 17 ms. A proton that stays for about half a beat is in the middle between "slow" and "fast". Yes.
:::

## One molecule, two lines {#sec:exh-one-molecule-two-lines}

Now to your prediction. In *N*,*N*-dimethylmethanamide both $\ce{CH3}$ groups sit on one nitrogen atom. If the bond between C and N were a normal single bond, it would turn, as all single bonds do, some billion times in a second. The two groups would change places all the time, and you would see one line.

You see two (@fig:exh-dmf-two-lines).

::: figure fig:exh-dmf-two-lines {fig=a2-09-dmf-two-lines width=1}
*N*,*N*-dimethylmethanamide in benzene at 25 °C. The two $\ce{CH3}$ groups stand at 2.38 and 1.88. The hydrogen of H-C=O stands at 7.66, on the left of the solvent. The record does not explain the small line at 1.19. Measured: record 709 of the BMRB, with the name *N*,*N*-dimethylformamide, by Francisca Jofre, Mark Anderson, John Markley and Ravi Rapolu, 500 MHz [@bmrb2026].
:::

The sheet is data, and the liquids stay in the laboratory. *N*,*N*-dimethylmethanamide can burn, it is harmful on the skin and when somebody breathes it in, and it may harm an unborn child [@pubchem2026]. Benzene causes cancer of the blood [@ncibenzene2024]. Only trained people handle them, under a hood.

The bond between C and N does not turn freely, then. Why? Draw the molecule in the second way (@fig:exh-partial). The lone pair of the nitrogen atom goes into the bond to carbon, and a pair of the C=O goes to the oxygen atom. Neither of the drawings is the molecule. The molecule is one thing between both, and its C-N bond is a part of a double bond. A double bond does not turn.

::: figure fig:exh-partial {fig=a2-09-partial-double-bond width=1}
The two drawings of the molecule. In the drawing on the right the bond between C and N is a double bond. One $\ce{CH3}$ stands on the side of the oxygen atom, and the other one on the side of the hydrogen atom.
:::

This also answers a question that you may have felt. Why should the two groups have different places at all? They sit on the same atom! Yes, but one looks at the oxygen atom and the other one at a hydrogen atom. As long as the bond does not turn, these are two different houses.

A part of a double bond turns after all, if you give it enough energy. In a warmer tube the molecule crosses the hill more often. The lines grow broad, and at some temperature they melt.

::: figure fig:exh-dmf-turns {fig=a2-09-dmf-turns interactive=exh-dmf-turns width=1}
The bond between C and N turns, and the two $\ce{CH3}$ groups change places. On the web page you turn it yourself and watch the energy. At 90 degrees the lone pair has no neighbour to help, and this is the top of the hill. The curve is a simple model with a height of 88 kJ/mol.
:::

## The height of the hill {#sec:exh-height}

Mordecai Rabinovitz and Alexander Pines measured this in 1969 with great care [@rabinovitz1969]. They warmed the pure liquid in an instrument of 60 MHz and compared each sheet with computed curves, as those of @fig:exh-five. Here are some of their rate constants for the exchange.

| Temperature in °C | $k$ in 1/s |
| --- | --- |
| 80 | 0.94 |
| 90 | 2.32 |
| 103 | 5.23 |
| 111 | 9.61 |
| 119 (the lines melt) | 15.61 |
| 128 | 29.20 |

Table: The exchange of the two methyl groups in liquid *N*,*N*-dimethylmethanamide. Six of twelve values from the paper, which found $k$ and the distance of the lines together, from the whole curves [@rabinovitz1969]. {#tbl:exh-dmf-rates}

A rate constant and a temperature are enough for the height of a hill. Volume P4 gives the relation in @eq:pas-height. We repeat it here:

$$ \Delta G^\ddagger = RT\ln\frac{k_\mathrm{B}T}{h\,k}. $$ {#eq:exh-hill}

The higher the hill, the smaller is $k$. The factor $k_\mathrm{B}T/h$ is the number of attempts in a second, about $10^{13}$.

::: example ex:exh-hill (A hill from two methyl groups)
The lines of *N*,*N*-dimethylmethanamide melt at 119 °C. The paper has their distance at 92 °C, 9.4 Hz, and at 112.5 °C, 8.6 Hz. It shrinks a little on the way up, so we take 8.5 Hz for 119 °C. How high is the hill?

*Rate.* From @eq:exh-melting-rate, $k_\mathrm{c} = 2.22 \times 8.5 = \qty{18.9}{1/s}$.

*Attempts.* $T = \qty{392.15}{K}$, so
$$ \frac{k_\mathrm{B}T}{h} = \frac{\qty{1.3806e-23}{J/K} \times \qty{392.15}{K}}{\qty{6.6261e-34}{J.s}} = \qty{8.17e12}{1/s}. $$

*Hill.* $\ln(8.17\times10^{12}/18.9) = 26.79$, and $RT = 8.314 \times 392.15 = \qty{3260}{J/mol}$. So
$$ \Delta G^\ddagger = \qty{3.260}{} \times \qty{26.79}{} = \qty{87.3}{kJ/mol}. $$

*Compare.* The whole curves gave 15.61 per second in @tbl:exh-dmf-rates, and with this rate the hill is $3.260 \times 26.98 = \qty{88.0}{kJ/mol}$. The rule was too high by a fifth, and the hill moved by less than 1 kJ/mol.

*Why is the rule off?* It asks for narrow lines without a coupling. Here the hydrogen of H-C=O splits each line a little, by 0.5 and 0.75 Hz. Our sum with these couplings gives 17 to 18 per second. So this is a part of the answer, and the rest stays open. A top that is nearly flat also looks flat to the eye.

*Is it reasonable?* The paper has 21.0 kcal/mol at 128 °C, which is 87.9 kJ/mol. A normal single bond, as in ethane, has a hill of about 12 kJ/mol. A full C=C double bond has more than 250. The C-N bond of this molecule lies between them.
:::

Look at what this experiment did not need. No clock was used, and no substance was used up. In every second as many molecules turn one way as the other way. All that the chemists did was to warm a tube and look when two lines become one.

How sure is the number? A part of the answer is good news. The rate stands under a logarithm. If your $k$ is wrong by a factor of two, the hill changes only by $RT\ln 2 = 2.3$ kJ/mol. The temperature matters more: 10 degrees too much gives a hill that is 2.3 kJ/mol too high. But hills from a whole *set* of temperatures are a harder matter. Gutowsky and Holm took the slope of the line of Arrhenius in 1956 and found $7 \pm 3$ kcal/mol for this molecule [@gutowsky1956]. With better instruments Rabinovitz and Pines found $20.5 \pm 0.2$. The first number was three times too small, although it came with an honest error bar. The slope depends on how well you read lines that are half melted, and the single point at the melting temperature does not. Put the melting point of 1956 into our two equations, and you get 86 kJ/mol; the paper itself gives about 22 kcal/mol, or 92 kJ/mol, for the Gibbs energy. Both are near the value of today. The simple question, "when do two lines become one?", had a good answer from the first day.

## A bigger magnet is a faster camera {#sec:exh-bigger-magnet}

The exposure depends on $\Delta\nu$ in *hertz*. In ppm the distance of two signals is always the same. In hertz it grows with the magnet, as you know from Chapter 7.

::: example ex:exh-bigger-magnet (The same tube in two magnets)
Two signals stand 1.00 ppm apart. At which rate do they melt at 100 MHz, and at which rate at 400 MHz?

*At 100 MHz* $\Delta\nu = \qty{100}{Hz}$, and $k_\mathrm{c} = 2.22 \times 100 = \qty{222}{1/s}$.

*At 400 MHz* $\Delta\nu = \qty{400}{Hz}$, and $k_\mathrm{c} = \qty{889}{1/s}$.

*Read it.* Let the tube have a temperature at which $k$ is 500 per second. The small magnet shows one hill. The big one shows two. The molecules are the same.

*And the two methyl groups?* In record 709 they stand $0.497 \times 499.84 = \qty{248}{Hz}$ apart. They would melt at 552 per second. With a hill of 88 kJ/mol this happens near 175 °C, far above the boiling point of the liquid. In a closed tube the pressure would rise, so this is a calculation, and nobody does it.
:::

So nobody can say "these lines melt at 119 °C" without naming the magnet. The hill is a property of the molecule. The melting temperature belongs to the molecule *and* the instrument.

## A ring that seems to have one kind of hydrogen {#sec:exh-ring-flip}

Cyclohexane has two kinds of hydrogen: six upright ones and six outward ones. You saw them in O1. Yet the sheet of cyclohexane in Chapter 7 has one single sharp line at 1.43. Did the chair lie to you?

The ring flips, and each flip makes the upright hydrogens outward ones. The hill is 43 kJ/mol high (@sec:trn-way-of-the-flip). At 25 °C this gives, with @eq:exh-hill read backwards, $k = \qty{1.8e5}{1/s}$. The two kinds stand about half a ppm apart, which is 29 Hz at 60 MHz. They melt at 64 per second. The ring is three thousand times too fast for the camera.

::: figure fig:exh-chair {fig=a2-09-chair-flip-lines width=1}
The rate of the flip of cyclohexane against the temperature, for a hill of 43 kJ/mol. The dashed line is the rate at which lines 29 Hz apart melt. Above it one line is seen, and under it two. Computed; the half ppm is a rounded value.
:::

In a colder tube the flips become rare. @fig:exh-chair says that at about $-66$ °C the line splits into two. The two kinds are coupled, and this moves the point by some degrees. The chairs were there all the time. The cold only made them stand still long enough.

::: check chk:exh-rate
@fig:exh-check-rate shows four sheets of one substance at four temperatures. In the coldest tube the two lines stand 40 Hz apart.

1. Put the sheets in order from cold to warm.
2. At which sheet is $k$ about 89 per second? How do you know?
3. In which sheets can you still say how many places there are?
4. Somebody measures the same tubes in a magnet that is five times as strong. Which sheet changes most?
:::

::: figure fig:exh-check-rate {fig=a2-09-check-rate width=1}
For @chk:exh-rate. Sheets A to D of one substance at four temperatures. Computed for this page.
:::
