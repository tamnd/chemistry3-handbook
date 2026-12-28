---
title: Weigh a drop
---

How do you measure the pull of an edge without a frame and without a film? Let a tap do it. Water grows slowly at the end of a tube, hangs there, and suddenly falls. The edge holds the drop until the weight wins. So the weight of the drop must tell us something about the tension. It does, but not what one thinks at first.

## The drop lets go {#sec:dro-the-drop-lets-go}

::: figure fig:dro-drop-lets-go {fig=p8-01-drop-lets-go width=1}
Five moments at the end of a tube. The drop grows, gets a neck, and the neck breaks. A small drop follows the large one. Drawn by hand.
:::

@fig:dro-drop-lets-go has two parts, a slow one and a quick one. In the first three pictures the drop hangs at rest. You could stop the water, and nothing would happen. Then comes a volume that is a little too large. From here on nobody has to add water. The drop pulls out its own neck, and the edge around the neck closes it.

The first thought is simple. The edge of the water runs around the end of the tube. Its length is $2\pi r$, where $r$ is the outer radius if water wets the end. The largest pull that this line can give is $2\pi r\gamma$. When the weight is as large as this pull, the drop falls:

$$ m_\text{ideal}\,g = 2\pi r\gamma. $$ {#eq:dro-ideal-drop}

P1 Chapter 14 has used this for a tube of 2 mm, and it gave 0.092 g. Now put a real drop on a scale. It weighs about 0.06 g. A third is missing. Where is it?

## Much stays behind {#sec:dro-half-stays-behind}

::: figure fig:dro-half-stays-behind {fig=p8-01-half-stays-behind width=1}
The last moment before the fall. The dashed line is the place where the neck breaks. The water above it stays at the tube.
:::

Two things are wrong with the first thought, and @fig:dro-half-stays-behind shows the larger one. The drop does not break at the end of the tube. It breaks at the neck, and the neck is lower. All the water between the tube and the neck stays behind. The scale never sees it.

The other fault is inside. The water in a drop is under a small pressure, because the edge is curved and squeezes it (Chapter 2). At the end of the tube this pressure pushes down on the water below. So it helps the weight, and the drop falls earlier than @eq:dro-ideal-drop says. Lord Rayleigh wrote that the simple formula has "little justification" [@maxwell1911]. If the drop were a straight column below the tube, the pressure alone would take away half of the pull.

Nobody can compute the right number with a pencil, because the end of the story is a quick motion. So Rayleigh weighed drops from tubes of many sizes. Here are his numbers, written as the share $f$ of the ideal weight that really falls.

| $\gamma/(\rho g r^2)$ | radius for water, mm | share $f$ |
| ---------------------- | ---------------------- | ---------------------- |
| 2.58 | 1.7 | 0.66 |
| 1.16 | 2.5 | 0.63 |
| 0.708 | 3.2 | 0.60 |
| 0.441 | 4.1 | 0.59 |
| 0.277 | 5.2 | 0.60 |
| 0.220 | 5.8 | 0.62 |
| 0.169 | 6.6 | 0.65 |

Table: The share of the ideal weight that falls. Computed from the table of Rayleigh in [@maxwell1911]. The first column is $(l_\mathrm{c}/r)^2$. The second is for water at 25 °C.

The first column holds the capillary length again. A tube is thin or wide only when you compare it with $l_\mathrm{c}$. And look at the last column. The tube gets four times as wide, and the share stays between 0.59 and 0.66. This is good luck, and a law lives from it.

::: law law:dro-tate (Drops from one tube)
Drops that fall slowly from the end of a tube of the radius $r$ have the weight
$$ m\,g = 2\pi r\gamma\,f. $$ {#eq:dro-tate}
For tubes from about $0.6\,l_\mathrm{c}$ to $2.4\,l_\mathrm{c}$ the share $f$ is between 0.59 and 0.66. So from the same tube the weights of two liquids stand nearly as their tensions:
$$ \frac{m_1}{m_2} \approx \frac{\gamma_1}{\gamma_2}. $$ {#eq:dro-tate-ratio}
:::

Thomas Tate found in 1864 that the weight goes with the width of the tube. He gave each drop at least 40 seconds to form [@maxwell1911]. This patience is a part of the law. A drop that is filled quickly takes in more water while its neck is already breaking, so it gets too heavy.

::: example ex:dro-tate (A drop from a wide tube)
Water at 25 °C drips slowly from a tube with an outer radius of 2.00 mm. What does a drop weigh?

*Ideal.* $m = 2\pi r\gamma/g = 2\pi\times\qty{2.00e-3}{m}\times\qty{0.0720}{N/m}/(\qty{9.81}{m/s^2}) = \qty{9.22e-5}{kg} = \qty{92}{mg}$.

*Share.* $\gamma/(\rho g r^2) = (2.71/2.00)^2 = 1.84$. This lies between the first two rows of the table, about half way, so $f\approx0.64$.

*Real.* $0.64\times\qty{92}{mg} = \qty{59}{mg}$. That is 0.059 mL, and seventeen such drops make one millilitre.
:::

## Two weights are better than one {#sec:dro-two-weights}

Suppose you want the tension of an unknown liquid. With one weight you need the radius of the tube, the share $f$ and a good scale. Each of the three brings its own error. With two weights from the same tube, one of the liquid and one of water, @eq:dro-tate-ratio needs none of the lengths. The radius drops out. The share drops out too, nearly. Even an error of the scale that is a constant factor drops out.

::: figure fig:dro-weight-gives-tension {fig=p8-01-weight-gives-tension width=1}
The weight of a slow drop against the tension of the liquid, for three tubes. The lines are computed with the shares of Rayleigh for liquids with the density of water. Each line is nearly straight and points at zero.
:::

The lines in @fig:dro-weight-gives-tension show the trick and its price. Each line is nearly straight, so the ratio of two weights is nearly the ratio of two tensions. "Nearly" means a few parts in a hundred, because $f$ changes a little when $\gamma$ and $\rho$ change. If you need more, you look up $f$ and correct it.

This is a habit worth learning: *measure a ratio when an unknown factor is the same in both measurements*. The lab with fifty drops lives from it (@sec:dro-fifty-drops).

## A picture in place of a scale {#sec:dro-a-picture}

Today most laboratories do not wait for the fall. They take a picture of the drop while it still hangs. Its outline is a fight between edge and weight, just as in @fig:dro-round-to-flat, but now the weight pulls the drop long. If the edge is strong, the drop hangs like a ball. If the edge is weak, it hangs like a pear. A program draws outlines for many values of $l_\mathrm{c}$ and keeps the one that fits. From $l_\mathrm{c}$ and the densities it gets $\gamma$.

This has two gains. The same drop can be measured again and again, so one can watch the tension change while something from the liquid goes to the edge. And the broken neck with its unknown share is gone. There is a loss, too. The program needs the true size of the picture. A length error of 1 % makes an error of 2 % in the tension, because $\gamma = \rho g l_\mathrm{c}^2$ has the length squared. You will see both in the data of @sec:dro-hanging-drops.

::: check chk:weigh-a-drop
1. Name the two reasons why a real drop weighs less than $2\pi r\gamma/g$.
2. Drops of water with soap from a tube weigh 26 mg. Drops of clean water from the same tube weigh 74 mg. The tension of the water is 72 mN/m. How large is the tension of the soap water, about?
3. A cook counts 20 drops of water for one millilitre. Would 20 drops of cooking oil from the same tube also make one millilitre?
4. You let the drops fall five times as fast. In which direction does your weight go wrong?
:::
