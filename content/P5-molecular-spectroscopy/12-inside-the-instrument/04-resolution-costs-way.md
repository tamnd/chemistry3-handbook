---
title: Resolution Costs Way
---

## How long until they are out of step? {#sec:ftr-out-of-step}

Two runners start together on a round track. One is a little faster. After the first round you can hardly see a difference. If you want to know *who* is faster, and by how much, you have to let them run for a long time. The closer their speeds are, the longer you wait.

Two colours do the same. The twins of hydrogen chloride at 2925.91 and 2923.74 cm⁻¹ differ by 2.17 waves in each centimetre. After a tenth of a millimetre they are practically in step. Only after $1/2.17$ = 0.46 cm has one of them gained a full wave (@fig:ftr-gain).

::: figure fig:ftr-gain {fig=p5-12-two-lines-go-out-of-step width=1}
The signals of two twins of hydrogen chloride together, against the difference of the ways. The fast waves of 2925 cm⁻¹ are far too fine for this scale, so you see only the band that they fill. It is narrow where the twins are out of step. Calculated from the measured places [@plyler1960, Table 9].
:::

Suppose now that the mirror stops after 0.1 cm. What is in the signal then? One wave that got a tiny bit weaker. The sum cannot know that two were at work. It will show *one* line. Nobody has made a mistake here. The information was never recorded, because the mirror had not gone far enough for the twins to show that they are two.

::: law law:ftr-way-and-lines (The way and the lines) {evidence=lab:ftr-from-the-raw-signal lean="none: a rule of thumb, with a factor near one that depends on how the signal ends"}
To separate two lines at the distance $\Delta\tilde\nu$, the difference of the ways must reach about
$$ \delta_\text{max} \approx \frac{1}{\Delta\tilde\nu}. $$ {#eq:ftr-way}
The mirror itself goes half as far. The smallest distance that a machine separates with its settings is its **spectral resolution**.
:::

So here is the answer to the question of the beginning: teeth that stand *half as far apart* need a mirror that goes *twice as far*. The speed has nothing to do with it. A slow mirror gives the same signal, only later.

Be careful with the word. A *high* resolution is a *small* number of wavenumbers. "The resolution is 0.5" means that lines half a wavenumber apart can be separated, and that is better than 4. Say it with the unit, and nobody gets confused.

::: example ex:ftr-co-and-its-teeth (Two combs)
In the band of carbon monoxide the teeth are 3.8 cm⁻¹ apart, and in the band of carbon dioxide at 2349 cm⁻¹ only 1.56 cm⁻¹. (Carbon monoxide has no smell and no colour, and it kills. A detector belongs in a home that burns something [@epaco2026]. Here both gases are only numbers.) How far must the mirror go for each comb?

**Solution.** For carbon monoxide
$$ \delta_\text{max} \approx \frac{1}{\qty{3.8}{}\ \mathrm{cm^{-1}}} = \qty{0.26}{}\ \mathrm{cm} = \qty{2.6}{}\ \mathrm{mm}, $$
and for carbon dioxide $1/1.56$ cm = 6.4 mm. The mirror goes 1.3 mm and 3.2 mm.

*That is the least.* With exactly this way you can just see that there are teeth. To see how high they are and how deep the gaps between them, go two to four times as far.
:::

## Hydrogen chloride melts {#sec:ftr-melts}

We have calculated what happens to the band when the mirror stops too early. The gas is always the same. Its lines are 0.15 cm⁻¹ wide, and one of the highest has a true height of 0.81 (@fig:ftr-way-lines).

::: figure fig:ftr-way-lines {fig=p5-12-way-makes-the-lines width=1 interactive=way-makes-the-lines}
One tooth of hydrogen chloride and its twin, for four ways of the mirror: from the same raw signal, only used up to a different point. On the site you choose the way yourself. Calculated.
:::

::: example ex:ftr-shorten-it (The same signal, cut shorter)
The raw signal goes up to $\delta$ = 4.15 cm. You use all of it, then a half, a quarter and an eighth. What happens to the line at 2925.91 and to its twin at 2923.74?

**Solution.** The program of this chapter says, with a soft end:

| Way used, cm | One divided by the way, cm⁻¹ | Height of the line | Height of its twin | Area of both, cm⁻¹ |
| ---: | ---: | ---: | ---: | ---: |
| 4.15 | 0.24 | 0.42 | 0.15 | 0.225 |
| 2.07 | 0.48 | 0.24 | 0.091 | 0.210 |
| 1.04 | 0.96 | 0.13 | 0.051 | 0.198 |
| 0.52 | 1.93 | 0.066 | no top of its own | 0.192 |

*Half the way, about half the height.* The line did not get weaker. It got wider, and the light that it takes is spread over more colours. Compare the last column: while the height fell to a sixth, the area lost only 15 percent. You know this from Chapter 10, where a blunt window did the same.

In the last row the twin is gone. It has melted into the foot of its neighbour. According to the rule, 0.52 cm should be enough for twins that stand 2.17 apart. It is *just* not enough, because one of them is three times as high as the other, and because of the soft end (@sec:ftr-windows). That is what the word "about" in the rule means.
:::

Not even 4.15 cm shows the true height of 0.81. For that the machine would have to be much sharper than the line is wide, and the mirror would have to go some ten centimetres. Is it worth it? That depends on your question. To say "this is hydrogen chloride", 0.52 cm is plenty. To see that chlorine has two kinds of atoms, you need 1 cm. To measure the pressure from the width, you need everything that the machine has.

::: figure fig:ftr-job {fig=p5-12-length-for-the-job width=1}
Four jobs, the resolution that each one needs, and what it costs in way and in readings, with one reading for each red wave. For the teeth and the twins this is the comfortable way, about four times the least one, so that the valleys between the lines are deep. Calculated.
:::

There is a limit to it, too. As soon as the machine is sharper than the line itself, a longer way shows nothing new. A band in a liquid is ten wavenumbers wide because the molecules make it so (Chapter 10). No mirror in the world will find teeth in it.

## Cut it off, or let it fade {#sec:ftr-windows}

There is one more choice. The mirror stops somewhere, and the signal ends there, although the waves of the thin lines would have gone on. What does the sum make of this sudden end?

It believes it. It is asked to build a signal that breaks off, and it does so, with *ears* on both sides of each line: small waves that go up and down, and in some places even below zero (@fig:ftr-windows). A light below zero! No detector has ever seen that. The ears come from the cut and from nothing else.

::: figure fig:ftr-windows {fig=p5-12-windows width=1}
One thin line and two ways to end its signal. On the left the signal stops at once. The line is narrow and has ears. On the right the signal is faded out gently. The ears are gone, and the line is wider. Calculated for a way of 2 cm.
:::

The cure is to turn the signal down gently before it ends, like a song on the radio. F5 Chapter 7 shows how. It costs something: the last readings count less, so the way is in effect shorter, and the line gets wider, for the usual soft end by a factor of 1.7. You pay with width for quiet feet. There is no way to have both.

Which one should you take? If you look for a *small* line beside a large one, take the soft end, because an ear of the large line could look like your small one. If two lines of about the same height will not come apart, you may try the hard end, and you say so in the caption.

::: remark rem:ftr-zeros (More points are not more information)
Many programs hang zeros on the end of the signal. Then the spectrum has more points, and it looks smoother. But the mirror has not gone any further. The zeros add points *between* the old ones, on the same curve. They do not separate anything.
:::

::: check chk:ftr-choose-the-way
@fig:ftr-check-way has four questions that somebody wants to answer with a spectrum.

1. Choose the shortest of the five ways that is long enough for each question.
2. For which question is a longer way of no use at all? Why?
3. A machine can go up to $\delta$ = 2 cm. For which of the four questions is it the wrong machine?
:::

::: figure fig:ftr-check-way {fig=p5-12-check-choose-the-way width=1}
Four questions and five ways. Put one cross in each row.
:::
