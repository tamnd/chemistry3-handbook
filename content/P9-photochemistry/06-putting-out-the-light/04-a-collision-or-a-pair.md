---
title: A Collision or a Pair
---

Get out your forecast from the beginning. Salt halves the glow. What does the lifetime do?

Until now we had only one kind of thief, one that comes by while the molecule is excited. There is a second kind.

## Pairs in the dark {#sec:qch-pairs-in-the-dark}

Put a dye D and a partner Q into a glass, and leave the lamp off. Perhaps nothing happens. But perhaps some of them stick together, in full darkness, and form a pair:

$$ \mathrm{D} + \mathrm{Q} \rightleftharpoons \mathrm{DQ}, \qquad K_\mathrm{s} = \frac{[\mathrm{DQ}]}{[\mathrm{D}][\mathrm{Q}]} . $$ {#eq:qch-pair}

Now the lamp goes on. A dye without a partner takes a photon and shines as always. A dye in a pair takes a photon too. But its partner is already there, in touch. The energy is gone within a moment, and this pair never shines.

::: figure fig:qch-pairs {fig=p9-06-pairs-before-the-light width=1}
Two glasses that shine half as strong as a glass without a partner. Left, every molecule can shine, but partners swim about and come by. Right, half of the molecules sit in dark pairs from the beginning, and the others are not disturbed. A drawing.
:::

How much light is left? The share of the dye that is free. From @eq:qch-pair the ratio of pairs to free molecules is $K_\mathrm{s}[\mathrm{Q}]$. So the free share is $1/(1 + K_\mathrm{s}[\mathrm{Q}])$, and

$$ \frac{F_0}{F} = 1 + K_\mathrm{s}[\mathrm{Q}] . $$ {#eq:qch-static}

Do you know this line? It is the line of Stern and Volmer, with another constant. *A plot of the glow is just as straight as for collisions.* Nothing in it tells you what happened.

::: definition def:qch-static-quenching (Static quenching) {lean="none: a definition, with nothing to prove"}
**Static quenching** is the loss of glow because some molecules sit in pairs with a partner before the light comes, and these pairs do not shine. The glow falls by $F_0/F = 1 + K_\mathrm{s}[\mathrm{Q}]$, where $K_\mathrm{s}$ is the equilibrium constant of the pair. The lifetime of what still shines stays $\tau_0$.
:::

The other kind, by meetings during the life of the excited molecule, is called *dynamic* or *collisional*. The words are old and not beautiful, but they say it: static stands, dynamic moves.

## The clock decides {#sec:qch-clock-decides}

Which measurement can tell the two apart? Think about *one* molecule that still shines.

In the glass with collisions it lives in danger. At each moment a partner may come. It must shine early, or it will not shine. So the light that we see is *early* light, and the lifetime is short. For collisions $\tau$ is one divided by the sum of all ways out, and a division gives

$$ \frac{\tau_0}{\tau} = 1 + k_\mathrm{q}\tau_0[\mathrm{Q}] . $$ {#eq:qch-lifetimes}

In the glass with pairs a molecule that shines has no partner near it. It lives as it always did. There are fewer such molecules, but each of them takes its full time. So $\tau = \tau_0$.

::: figure fig:qch-other-clock {fig=p9-06-same-glow-other-clock width=1 interactive=same-glow-other-clock}
Photons counted after a flash, invented. Grey, the dye without a partner. In both glasses half of the light is left. Left, pairs: the glow begins half as high and falls as slowly as before. Right, collisions: it begins at the full height and falls twice as quickly. On the web page you go through it in steps.
:::

Look at the first moment in @fig:qch-other-clock. With collisions the glow begins as bright as without a partner, because at time zero nobody has been robbed yet. With pairs it begins at one half, because half of the molecules were lost before the start. The areas under both curves are equal, and a lamp that shines all the time shows only the area.

So the answer to the question of the beginning is: *you cannot know it.* The brightness by itself does not decide. A paper of 2026 says the same with more mathematics. It asks what a set of data can prove at all, and it finds that the brightness by itself does not separate the two cases, while brightness and lifetime together do [@gong2026].

And quinine with chloride? For this pair the clock has been read. The rate constant of $5.2 \times 10^{9}$ comes from lifetimes that get shorter with more salt [@gutow2005]. The thief came by chance.

::: misconception mis:qch-fewer-molecules (Less glow means that fewer molecules are left)
*Why people think so.* In many measurements more light means more substance. A weaker glow then seems to say that substance has gone.

*What is wrong* (@sec:qch-clock-decides). In the glass with collisions *all* molecules are there, and all of them can shine. Each one has less time. In the glass with pairs all of them are there too, but some are taken by a partner. In no case has the dye been destroyed.

*A test.* Think of a street with lamps that flash. The street gets half as bright. Are half of the lamps out, or is each flash half as long? A photograph with a long exposure cannot tell. A film can.
:::

::: figure fig:qch-lamps {fig=p9-06-error-dimmer-means-fewer width=1}
Two streets that are equally bright in the mean. In the upper one half of the lamps are out. In the lower one all lamps work, but each flash is half as long. A drawing.
:::

::: misconception mis:qch-line-proves (The plot is a straight line, so the partners collide)
*Why people think so.* The law is derived from collisions. The data obey the law. So the idea behind it must be right.

*What is wrong* (@sec:qch-pairs-in-the-dark). Two ideas predict the same line. A line that fits both can choose neither.

*A test.* Ask for the lifetime at the same concentrations. If somebody has only the brightness, ask for the slope and the lifetime without a partner, and compute $k_\mathrm{q}$. If it is far above the limit of the liquid, the idea of collisions is dead (@sec:qch-the-limit). If it is below, the question stays open.
:::

## A second witness {#sec:qch-second-witness}

Not every laboratory has a clock for nanoseconds. Is there another way? Warm the glass a little.

Collisions become *more* frequent. Warm water is thinner, and everybody swims faster. From 10 to 40 °C the limit in water goes from $4.8 \times 10^{9}$ to $10.6 \times 10^{9}$ L/(mol s), more than twice as much (@sec:cro-liquids). So the line gets steeper.

Pairs become *fewer*. Most pairs that form by themselves give off heat when they form, and warmth pulls them apart. $K_\mathrm{s}$ falls, and the line gets flatter [@brandt2010].

::: figure fig:qch-warm {fig=p9-06-warm-tells-too width=1}
Lines of the same partner in a cold and in a warm glass. Left, collisions: the warm line is steeper. Right, pairs: the warm line is flatter. A sketch with slopes that we chose.
:::

This witness is weaker than the clock. $\tau_0$ may change with the temperature too, and there are pairs that hold together better in the warmth. But two witnesses who say the same are better than one.

There is a third one, and it needs only a spectrometer. A collision happens after the photon was taken. It cannot change *which* light the dye takes. A pair is there before the photon, and it is a new thing with a new cloud. So the absorption spectrum may shift a little when pairs form [@tonet2024].

## Both at once {#sec:qch-both-at-once}

Nature does not promise to use one way only. What if a partner forms pairs *and* comes by?

::: derivation der:qch-both (Two ways, one curve) {lean="none: a product of two shares"}
**What we want.** The glow that is left when a dye forms dark pairs with the constant $K_\mathrm{s}$ and is also quenched by collisions with $K_\mathrm{SV}$.

**Step 1. Who can shine at all?** Only the free molecules. Their share is $1/(1 + K_\mathrm{s}[\mathrm{Q}])$.

**Step 2. Who of them does shine?** A free molecule can be robbed on its way. Of the free ones the glow keeps the share $1/(1 + K_\mathrm{SV}[\mathrm{Q}])$.

**Step 3. Multiply.** One must pass both gates. So the shares multiply, and turned around this is
$$ \frac{F_0}{F} = (1 + K_\mathrm{SV}[\mathrm{Q}])(1 + K_\mathrm{s}[\mathrm{Q}]) . $$ {#eq:qch-both}

**Step 4. And the clock?** It sees only the free molecules. So $\tau_0/\tau = 1 + K_\mathrm{SV}[\mathrm{Q}]$, as before.

**Check.** Set $K_\mathrm{s} = 0$, and the line of collisions is back. Set $K_\mathrm{SV} = 0$, and the line of pairs is back.
:::

Multiply it out, and you find a term with $[\mathrm{Q}]^2$. So the plot is no line any more. It bends *upwards*.

::: figure fig:qch-curve {fig=p9-06-curve-from-two-ways width=1}
A partner with $K_\mathrm{SV} = 100$ L/mol and $K_\mathrm{s} = 20$ L/mol, a model. The brightness follows the upper curve. The lifetime follows the straight line. The gap between the two belongs to the pairs.
:::

::: example ex:qch-both (Take the two ways apart)
*The question.* A dye with a partner gives $F_0/F = 2.4$ at 10 mmol/L and 12 at 50 mmol/L. The lifetimes give $\tau_0/\tau = 2.0$ and 6.0. How large are the two constants?

*Work.* The lifetimes know only the collisions. From the first one, $1 + K_\mathrm{SV} \times 0.010 = 2.0$, so $K_\mathrm{SV} = 100$ L/mol. The second one says the same: $5.0/0.050 = 100$.

Now divide the brightness by it. At 10 mmol/L there remains $2.4/2.0 = 1.2$, and at 50 mmol/L there remains $12/6.0 = 2.0$. This is $1 + K_\mathrm{s}[\mathrm{Q}]$. So $K_\mathrm{s} = 0.2/0.010 = 20$ L/mol, and $1.0/0.050 = 20$ L/mol.

*Look back.* Both concentrations give the same pair of constants. If they did not, the product would be the wrong picture.
:::

At high concentration a line can also bend upwards for a third reason. Then a partner is often so near by chance, at the very moment of the flash, that it need not walk. It is no pair, for nothing holds it, but it acts at once like one [@brandt2010]. We only name it here.

::: figure fig:qch-decision {fig=p9-06-decision-in-three-questions width=1}
From the data to the kind of quenching in three questions. The clock is the judge, and the warmth is a witness.
:::

::: check chk:qch-collision-or-pair
@fig:qch-check-pair shows two invented dyes with partners. The filled squares are from the brightness, the open rings are from the lifetime.

1. Which kind of quenching is at work in the left plot, and which one in the right plot?
2. Read the constant in both.
3. Both dyes have $\tau_0 = 5$ ns. For which plot may you compute $k_\mathrm{q}$? Do it.
4. Somebody shows you only the squares of both plots. What can you say?
:::

::: figure fig:qch-check-pair {fig=p9-06-check-collision-or-pair width=1}
For @chk:qch-collision-or-pair. The points are invented.
:::
