---
title: Cream and Dressing
---

Shake oil and vinegar, and you have a dressing for one minute. Add a spoon of mustard or yolk and shake again, and it stays for the whole meal. The oil is the same, and so is your arm. *What has the spoon brought?*

## Drops in debt {#sec:fom-drops-in-debt}

::: definition def:fom-emulsion (Emulsion) {lean="none: a definition"}
An *emulsion* is drops of one liquid in another one with which it does not mix. The liquid of the drops is the *inner* one, the other is the *outer* one. *Oil in water*, short o/w, is drops of oil in water, and *water in oil*, w/o, is the other way round.
:::

You had cream, butter and mayonnaise in *Food Chemistry* (@sec:yol-outside). Here we count what they cost.

::: example ex:fom-cream (A skin as large as a table)
*Question.* In a small glass there is 0.8 mL of oil, in drops 5 µm wide. How large is the skin between oil and water, and how much guard does it need?

*Plan.* The area for each volume is $3/r$, by @eq:dro-area-per-volume. Then divide by the place that one molecule takes.

*Work.* With $r = \qty{2.5}{µm}$ we have
$$ A = \frac{3V}{r} = \frac{3\times\qty{0.8e-6}{m^3}}{\qty{2.5e-6}{m}} = \qty{0.96}{m^2} . $$
A small soap needs about 0.5 nm² for each head. That makes $1.9\times10^{18}$ molecules or 3.2 µmol, less than a milligram. A protein covers it with about 2 mg for each square metre, so with 1.9 mg.

*Check.* Count the drops: $0.8\times10^{-6}/(6.5\times10^{-17}) = 1.2\times10^{10}$, each with $7.9\times10^{-11}$ m² of skin. That gives 0.96 m² again.

*What it means.* A small table fits into a spoon. One milligram of guard is enough for it, and *without* this milligram the table is gone within a minute.
:::

At 5 mN/m between oil and water with soap this skin is worth 5 mJ. That is next to nothing for your arm, and still the emulsion can never pay it back by itself. Its drops always gain when they join. Chapter 9 showed the one exception, where the tension becomes so low that the drops come by themselves (@def:pck-microemulsion). Cream and dressing are not of this kind. *They live because the way out is blocked, as in Chapter 11, and not because they are happy.*

## Which liquid is outside? {#sec:fom-which-outside}

You would guess that there is more of the outer liquid. Mayonnaise says no. It has four times as much oil as water, and the water is outside.

::: law law:fom-bancroft (Bancroft's rule)
The liquid in which the guard dissolves better becomes the *outer* one. This is a rule with exceptions, and no law of nature [@wikipediabancroftrule2026].
:::

::: figure fig:fom-inside-outside {fig=p8-12-oil-in-water-water-in-oil width=1}
The same two liquids in the same amounts, with two guards. Left, a guard with a large head: drops of oil. Right, a guard with two large tails: drops of water.
:::

Why should this be? When you shake, *both* kinds of drops are there at the start. Then they meet, and the kind that joins more slowly is left over. Think of two drops of oil in water that come close. The film between them is water. The soap that they need for their skins is in just this film, near at hand, and a thin place in it heals (@fig:fom-outside). Now two drops of water in oil with the same soap. The film between them is oil, and there the soap is missing. It sits inside the drops, on the wrong side. These drops join, and the first ones stay.

::: figure fig:fom-outside {fig=p8-12-outside-is-where-it-dissolves width=1}
Two pairs of drops meet, with one kind of guard that likes water. Above, drops of oil: the guard is in the film between them. Below, drops of water: the guard is in the drops, and the film is empty.
:::

A second reason you know from Chapter 9. A head that is larger than the tails bends the layer around the oil (@def:pck-packing-number). Both reasons speak for the same side most of the time.

Since 1949 there is a number for it, the *HLB*. It goes from 0, all oil, to 20, all water (@fig:fom-hlb). William Griffin set it up from trials, and a common formula takes 20 times the share of the head in the mass [@wikipediahlb2026].

::: figure fig:fom-hlb {fig=p8-12-hlb-line width=1}
The line of the HLB and what the numbers are used for [@wikipediahlb2026]. The ranges overlap, and they come from experience.
:::

Take it as the size of a shoe. It says where to begin to try. It knows nothing about salt, nothing about how warm it is and nothing about the oil. A second way to count, by groups, gives 40 for our guide, and this is not even on the line. *A number that helps in the shop is not yet a property of a molecule.*

## Guards of stone {#sec:fom-guards-of-stone}

In 1903 Walter Ramsden saw that solid grains gather in the skin of liquids, and in 1907 Spencer Pickering described emulsions that are held by grains only [@ramsden1903; @pickering1907; @wikipediapickeringemulsion2026]. No soap is in them.

::: definition def:fom-pickering (Pickering emulsion) {lean="none: a definition"}
A **Pickering emulsion** is an emulsion whose drops are guarded by solid grains that sit in the interface.
:::

What does a grain look for between two liquids? It has no head and no tail. It wins by standing in the way. Where the grain sits, there is no interface, and interface costs.

::: theorem thm:fom-grain-at-interface (A grain in the skin) {lean="none: a balance of surface energies from Young's law, no statement for Lean"}
A ball of radius $r$ whose contact angle is $\theta_\mathrm{c}$, measured through the water, sits in an interface with the tension $\gamma$. To push it out into the water costs
$$ E = \pi r^2 \gamma\,(1-\cos\theta_\mathrm{c})^2 . $$ {#eq:fom-grain}
To push it out into the oil costs the same with $+\cos\theta_\mathrm{c}$.
:::

::: proof
Move the ball from the water into the interface until the angle is right. Two areas change.

*Skin of the ball.* The cap that now stands in the oil has the area $2\pi r^2(1-\cos\theta_\mathrm{c})$. On it water is replaced by oil. For each square metre this costs $\gamma_\mathrm{so}-\gamma_\mathrm{sw}$, and by Young that is $\gamma\cos\theta_\mathrm{c}$ (@law:wtn-young).

*Interface.* A round piece with the area $\pi r^2\sin^2\theta_\mathrm{c}$ is gone, and with it the price $\gamma$ for each square metre.

Together, with $c = \cos\theta_\mathrm{c}$ and $\sin^2\theta_\mathrm{c} = 1-c^2$,
$$ \Delta E = \pi r^2\gamma\left[2(1-c)\,c - (1-c^2)\right] = -\pi r^2\gamma\,(1-c)^2 . $$
This much is won on the way in and has to be paid on the way out.
:::

::: example ex:fom-grain (Soap comes and goes, a grain stays)
*Question.* How firmly does a ball sit in the skin between oil and water, with 50 mN/m and an angle of 90°? Compare it with a molecule of soap.

*Work.* For $r = \qty{10}{nm}$ it is $\pi\times10^{-16}\times0.050 = \qty{1.6e-17}{J} = 3800\,k_\mathrm{B}T$. For 50 nm it is 95,000 $k_\mathrm{B}T$. At 30° or at 150° only 2 percent of this is left for the easier way out.

*Check.* The number goes with $r^2$. A ball as small as a molecule, 0.3 nm, would have 3 $k_\mathrm{B}T$, so it would come and go. That is what small molecules do.

*What it means.* A molecule of a small soap costs about ten $k_\mathrm{B}T$ to take out, and it comes and goes all the time (Chapter 8). A grain of 10 nm never leaves by chance. *Such a skin does not get tired.*
:::

::: figure fig:fom-grain-deep {fig=p8-12-grain-sits-deep width=1}
How firmly a ball of 10 nm sits, against its angle, with 50 mN/m. The three small pictures show where it sits. The easier way out counts, so the curve has its top at 90°.
:::

The angle also decides who is outside. A grain that is wetted more by the water sits more on the water side, and the skin bends around the oil. A grain that is wetted more by the oil gives drops of water. *It is Bancroft's rule once more, with wetting in place of dissolving.*

::: figure fig:fom-grains {fig=p8-12-grains-as-guards width=1}
A drop of oil with a coat of grains, cut open. Two such drops touch grain on grain. The film of water between them has nowhere to go thin.
:::

You have eaten such guards. In whipped cream it is no soap that holds the bubbles, but half-solid drops of fat that sit at the air and stick together (@sec:yol-cream-foam).

## Four ends {#sec:fom-four-ends}

An emulsion has the same three deaths as a foam (@sec:fom-three-ways), and one more (@fig:fom-four-ends). *Rise* is the drainage of drops (@law:stl-stokes). *Stick* is Chapter 11, and Section 12.2 has given a new reason for it. *Join* is the broken wall. *Feed* is ripening, here with oil that goes through the water.

::: figure fig:fom-four-ends {fig=p8-12-four-ends-of-an-emulsion width=1}
Four ends of an emulsion. After rising and sticking a stir brings everything back, because each drop still has its skin. After joining and feeding nothing brings it back but new work.
:::

Which of them do you stop with which guard? Smaller drops rise more slowly, with the square of the size. A charge stops the sticking until salt comes. A coat of chains stops it also in salt, as in milk (@sec:fom-no-salt). A firm skin of protein or grains stops the joining. *Feeding is the hard one,* because no skin of soap keeps single molecules of oil inside. There it helps only that a cooking oil hardly dissolves in water. A dressing from the kitchen dies of rising and joining, long before it could die of feeding.

## A crowd that stands {#sec:fom-crowd}

And the spoon in the mayonnaise? No net holds it. The drops do it by their number (@fig:fom-crowd).

As long as they are few, each one finds a way past its neighbours. Equal balls that are poured together touch at about 64 percent, and stacked in the best order they fill 74 (@sec:yol-box). Mayonnaise has more. So its drops must be of many sizes, or be pressed out of shape, and mostly they are both. A pressed drop has more skin than a round one. Skin costs, and so the drop pushes back.

::: figure fig:fom-crowd {fig=p8-13-drops-in-a-crowd width=1}
Drops of oil in water. Left, few of them: a liquid. Middle, they touch, and this is the border. Right, they are pressed flat, with thin walls of water between them, and the whole crowd stands. Drawn in one plane, where the numbers are other ones than in a glass.
:::

How hard does it push? The one pressure that a drop has is that behind its curved skin (@thm:crv-laplace). So the stiffness $G$ of the crowd cannot be far from
$$ G \sim \frac{\gamma}{r} , $$ {#eq:fom-crowd}
and near the border, where the drops hardly touch, it is far less. With 5 mN/m and drops of $r = \qty{2.5}{µm}$ this is 2 kPa, as much as a firm jelly. It is a guess at the size and no more, for we have only asked which pressure is there at all. But it tells you two things. *The same oil in finer drops is stiffer.* In *Food Chemistry* an emulsion began to flow at 99 Pa, and only at 27 Pa after its drops had grown to more than twice their width (@sec:yol-small-stiff). That is the stress at which the crowd gives way, and it goes the same way. And a mayonnaise in which the guard fails does not only part. It runs, because the crowd is gone.

You know this picture. It is the dry foam of @sec:fom-three-films, with oil in place of gas.

::: check chk:fom-emulsion
1. A cream leaves a film of fat on the finger that water does not take away. Which liquid is outside?
2. A guard dissolves only in oil. You shake it with 70 percent of water and 30 percent of oil. What does Bancroft's rule expect?
3. In @eq:fom-grain, what happens at an angle of 0°, and where is the grain then?
4. Milk is left standing, and cream lies on top. Which of the four ends is it, and how do you undo it?
:::
