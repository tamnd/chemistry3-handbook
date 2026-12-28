---
title: Light gets slower
---

A pane of glass takes nearly nothing away from the light. Still something happens on the way. The light comes out a little later than it would without the pane, and a part of it comes back. Both have one cause, and one number tells them both.

## Electrons that lean {#sec:lum-lean}

Light is an electric field that swings up and down, about $5 \times 10^{14}$ times in a second. When it passes an atom, it pulls the electrons to one side and then to the other. The electrons lean with the light. They do not leave their atom, and in a clear solid they take no energy for good.

But a charge that swings sends out a wave of its own. So each atom on the way sends out a small wave with the same rhythm, a little behind the wave that shook it. Add all these small waves to the light that comes in. The sum is again one wave with the same rhythm, and its crests move forward more slowly (@fig:lum-lean).

::: figure fig:lum-lean {fig=m3-09-electrons-lean-with-light width=1}
A wave goes through a slab. In the slab the electrons lean up and down with the light. The crests stand closer together there, and behind the slab the wave is late. Not to scale: between two real crests lie more than a thousand atoms.
:::

::: definition def:lum-refractive-index (Refractive index) {concept=refractive-index lean="none: a definition by a ratio, with nothing to prove"}
The **refractive index** $n$ of a solid says how many times slower the crests of light move in it than in empty space:

$$n = \frac{c}{v} = \frac{\lambda_\text{empty}}{\lambda_\text{solid}}$$ {#eq:lum-index}

It has no unit, and it belongs to one wavelength.
:::

The rhythm does not change at the face, because the electrons swing as the light tells them. So the *wavelength* must shrink. Yellow light of 589 nm has a wavelength of 387 nm in window glass and of 244 nm in diamond.

| Solid or liquid | $n$ at 589 nm |
| --- | ---: |
| ice | 1.310 |
| water | 1.333 |
| magnesium fluoride | 1.378 |
| fused silica, the glass of pure SiO₂ | 1.458 |
| window glass | 1.523 |
| table salt | 1.544 |
| sapphire, Al₂O₃ | 1.768 |
| zinc oxide | 2.003 |
| diamond | 2.417 |
| titanium dioxide, rutile | 2.613 |

The values are from an open collection of measured indices [@polyanskiy2024]. For crystals with two values we give the ordinary one. Air slows the light so little that we take its index as 1.

Two things make a large index. First, there must be *many* electrons in each piece of space. Second, they must be *easy to lean*. Electrons that are held tightly lean little. This is the case in a fluoride, and the same tight hold gives it a wide gap. Zinc oxide holds its electrons less tightly. Its gap of 3.35 eV lies only just above visible light [@strehlow1973], and its index is large. Diamond has a wide gap and a large index at once, because its atoms sit so close together.

## What one face throws back {#sec:lum-one-face}

Go to a window in the evening, when the lamp in the room is on. You see yourself in the glass. The pane is not a mirror, but each of its faces throws a small part of the light back.

Why at the face? Inside the glass the small waves of neighbouring layers cancel each other in the backward direction. At the face the last layer has no partner, and its wave goes back. The larger the step in the index, the more comes back. For light that falls straight on a face between two clear things the share is

$$R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2$$ {#eq:lum-face}

We state this and do not prove it. The rest, $1 - R$, goes in. The rule counts the *difference* of the indices. It does not ask how large each one is. A face between two solids with the same index throws back nothing, and nobody can see it.

::: figure fig:lum-one-face {fig=m3-09-one-face-throws-back width=1}
The share of straight light that one face against air throws back. The line is @eq:lum-face. The dots stand at the measured indices of eight solids and of water [@polyanskiy2024].
:::

::: example ex:lum-one-face (Water, glass, diamond, silicon)
*How much of the light does one face throw back when it comes from air?*

*Water.* The step is $1.333 - 1 = 0.333$ and the sum is 2.333. The ratio is 0.143, and its square is 0.020. So 2.0 percent come back.

*Window glass.* $0.523/2.523 = 0.207$, and the square is 0.043. This is 4.3 percent.

*Diamond.* $1.417/3.417 = 0.415$, and the square is 0.172. So 17 percent come back, four times as much as from glass. This is a good part of its shine.

*Silicon.* For yellow light its index is about 3.97 [@polyanskiy2024]. The square of $2.97/4.97$ is 0.36. More than a third comes back, and so a bare plate of silicon looks like metal. A solar cell cannot do its job with such a loss, and it gets a thin layer on top (@exr:lum-no-reflection).

*Back.* Turn the light around, from glass into air. The step has the other sign, and the square forgets it. Going out costs the same 4.3 percent as going in.
:::

A pane has two faces. Each throws back 4.3 percent, and a little of that goes to and fro in the pane. All in all 92 percent of the light goes through, and 8 percent do not. The best window glass of the world cannot let all the light pass, as long as its faces are bare.

## Blue is slower than red {#sec:lum-blue-slower}

The index belongs to one wavelength. How much does it change with the colour? In 1965 Ian Malitson measured fused silica with great care, from the ultraviolet far into the infrared. He put his results into one formula with six constants [@malitson1965]. @fig:lum-prism is drawn from it.

::: figure fig:lum-prism {fig=m3-09-prism-and-colours width=1}
Left: the index of fused silica against the wavelength, from the six constants of Malitson [@malitson1965]. Right: a prism of window glass with an angle of 60° at the top. It turns violet more than red. The difference is drawn larger than it is.
:::

In violet light, at 436 nm, the index is 1.467. In red light, at 656 nm, it is 1.456. The difference is less than one percent, and it is enough for a rainbow. The reason is the gap again. The photons of blue light bring more energy, so they stand nearer to the step that would lift an electron. The nearer the light is to this step, the more the electrons lean.

To see colours, one needs a rule for the direction.

::: law law:lum-refraction (The law of refraction) {lean="none: a law of measured directions, stated here without its proof"}
Light goes from a solid with the index $n_1$ into one with $n_2$. The angles $\theta_1$ and $\theta_2$ are measured from the line that stands upright on the face. Then

$$n_1 \sin\theta_1 = n_2 \sin\theta_2$$ {#eq:lum-refraction}
:::

Think of a row of people who walk hand in hand and come to deep sand at a slant. One end reaches the sand first and slows down, and the row turns. In the slower solid the light runs closer to the upright line. Light that comes from air at 45° runs in window glass at 27.7°, because $\sin 45°/1.523 = 0.464$.

A prism turns the light twice in the same sense. With an angle of 60° at the top, a prism of window glass turns violet light of 436 nm by 40.1° and red light of 656 nm by 39.0°. This is one degree of difference. On a wall 2 m away the two ends of the rainbow are nearly 4 cm apart.

::: check chk:lum-which-stone
::: figure fig:lum-check-stone {fig=m3-09-check-which-stone width=1}
Three clear stones and the share of light that one face of each throws back.
:::

1. Which stone has the largest index? How do you see it without any sum?
2. One of the three is table salt, one is sapphire, and one is diamond. Which is which?
3. You lay the three stones into cooking oil with an index of 1.47. Which one is hardest to see?
4. A friend says: "Diamond throws back more light because it is harder." What do you answer?
:::
