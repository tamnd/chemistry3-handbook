---
title: How it is measured
---

A counted model knows where each atom is. In a real cup nobody sees the atoms, and they change their places billions of times in a second. So how did the curve of water get into this book?

By waves. S14 told you what X-rays do to a crystal: the waves from its layers are in step in a few directions only, and the plate gets spots (@def:brg-x-ray-diffraction). A liquid has no layers. Send the same rays through water, and the spots are gone. But the plate is not evenly grey. It has soft rings (@fig:rdf-screen).

::: figure fig:rdf-screen {fig=p6-11-rings-on-a-screen width=1}
What arrives behind the sample. Left: a crystal gives points. Right: water at 20 °C gives soft rings; how dark they are follows the measured curve of [@benmorewater2019].
:::

A ring means that some distances are more common than others. Let us find out which.

## Two atoms {#sec:rdf-two-atoms}

Take only two atoms. A wave comes in, and each atom sends a part of it on in all directions. To a far screen the way from one atom is a little longer than from the other. If the difference is a whole wave, the two make each other stronger. If it is half a wave, they cancel.

::: figure fig:rdf-two-waves {fig=p6-11-waves-from-two-atoms width=1}
Two atoms and one wave. The marked piece is the difference of the two ways. It depends on the angle, on the distance, and on how the pair lies.
:::

How fast does this go when you look farther and farther to the side? One number tells it. Call $2\theta$ the angle between the beam and the place on the screen, as S14 did, and $\lambda$ the wavelength. Then
$$ Q = \frac{4\pi\sin\theta}{\lambda}. $$ {#eq:rdf-q}
Its unit is one over a length. Compare with the rule of Bragg, $\lambda = 2d\sin\theta$ (@law:brg-bragg): layers at the distance $d$ have their first spot at $Q = 2\pi/d$. *A small distance has a large $Q$.* With $Q$ nobody needs to know which wavelength was used. (P6 has another $Q$, the sum over the states of a sample. In this section $Q$ is only the number of @eq:rdf-q.)

In a liquid the pairs lie in all directions. So we need the mean.

::: derivation der:rdf-all-directions (The mean of all directions) {lean="none: a mean over a sphere, by an integral of a cosine"}
Let $\alpha$ be the angle between the line of the two atoms and the direction in which $Q$ counts. The one wave is late by the angle $Qr\cos\alpha$. The two waves together have the strength 2 plus twice the cosine of this angle: 4 in step, and 0 against each other.

The line can point to any place on a ball. Cut the ball into thin slices of the same height. *All slices have the same area*; Archimedes knew this. So $x = \cos\alpha$ has every value from $-1$ to $1$ with the same chance. The mean of the cosine is
$$ \tfrac12\int_{-1}^{1}\cos(Qrx)\,\mathrm{d}x = \frac{\sin(Qr)}{Qr}. $$ {#eq:rdf-mean-wave}
:::

@fig:rdf-pair-wave shows this function. It is one in the beam, falls under zero, and has a first top at $Qr = 7.73$. Then it dies away. So one distance gives one ring, and then weaker ones.

::: figure fig:rdf-pair-wave {fig=p6-11-one-distance-one-ring width=0.9}
The mean over all directions of a pair, $\sin(Qr)/(Qr)$, computed. The first valley is at 4.49 and the first top is at 7.73.
:::

::: example ex:rdf-ring-of-a-pair (Where the ring should be)
Two neighbours in water are 0.28 nm apart. The X-rays have a wavelength of 0.100 nm. Where is the ring?

$Q = 7.73/0.28\ \mathrm{nm} = 27.6$ per nm. Then $\sin\theta = Q\lambda/(4\pi) = 0.220$, and $\theta = 12.7°$. The ring stands at $2\theta = 25.4°$ from the beam.

The measured curve has a top at 29.5 per nm, and one more at 21.0. So the pair of nearest neighbours is part of the story. It is not all of it, because there are farther neighbours too.
:::

## All pairs, and the way back {#sec:rdf-way-back}

Now add up all pairs. A molecule has $4\pi r^2\rho\,g(r)\,\mathrm{d}r$ neighbours in each shell, and each of them gives the wave of @eq:rdf-mean-wave. Take away what an even filling would give, because this part goes only into the beam. What is left is called the *structure factor*:
$$ S(Q) = 1 + 4\pi\rho\int_0^\infty r^2\,\bigl(g(r) - 1\bigr)\,\frac{\sin(Qr)}{Qr}\,\mathrm{d}r. $$ {#eq:rdf-s-of-q}

(It has nothing to do with the entropy. We write it with its $(Q)$ each time.) And now the good news. F1 taught you a tool that takes a hum apart into tones (@def:wav-fourier). The same tool works on a curve of distances. It can also be run backwards:
$$ g(r) = 1 + \frac{1}{2\pi^2\rho}\int_0^\infty Q^2\,\bigl(S(Q) - 1\bigr)\,\frac{\sin(Qr)}{Qr}\,\mathrm{d}Q. $$ {#eq:rdf-back}
*From rings on a screen to distances in a cup.* Nobody has to guess a structure first.

::: figure fig:rdf-from-rings {fig=p6-11-from-rings-to-g width=1}
Water at 20 °C. Left: the measured $S(Q)$. Right: the $g(r)$ of the authors, and the one that our program made from the left curve by @eq:rdf-back. Data of [@benmorewater2019], CC BY 4.0, with other units.
:::

We tried it (@fig:rdf-from-rings). The left curve is measured. The right one has two lines: one from the authors, and one from our own program with the left curve. The peak is at 0.280 nm in theirs and at 0.282 nm in ours. But ours has the height 2.2, and theirs 2.6. Who is wrong?

Nobody. The integral wants $Q$ up to infinity, and the instrument stops at 202 per nm. If you cut the sum there, you get small false waves on the curve. (Look at 0.23 nm: both lines have a little hill where no molecule can be.) If you end it softly, as we did, the false waves go and the peak gets lower and wider. The authors had another treatment. *So the place of a peak is safe, and its height is less safe.* If you read that a peak in a liquid is "2.6 high", ask how they came from $Q$ to $r$.

## What an experiment sees {#sec:rdf-who-sees-what}

| | what it sees | what it does not see |
| ---------------- | --------------------------------------- | -------------------------------------- |
| X-rays | electrons, so mostly the heavy atoms | hydrogen, nearly not |
| neutrons | nuclei, also those of hydrogen | electrons |
| a counted model | each centre, at each moment | whether the pair curve is the true one |

Table: Two measurements and a model.

X-rays meet the electrons of an atom. In water nearly all of them are around the oxygen. So the curve of this chapter is the one of oxygen to oxygen. Neutrons meet the nuclei, and hydrogen is no weak one for them. Heavy hydrogen gives another signal than light hydrogen, though the chemistry is almost the same [@wikipedianeutrondiffraction2026]. With both one finds out how the hydrogen atoms lie.

The argon of Section 3 was measured with neutrons by Yarnell and others, in 1973 [@yarnell1973]. They had the false waves too, and they used what they knew: *inside an atom there is no second atom*. So each wave at a small $r$ must be false. They set it to zero, went back to the rings, and did this again and again until nothing false was left. In 2025 others took the same rings [@sullivan2025]. They asked for all curves that fit the rings, are zero inside the atom, and go to one far away. The mean of these curves is our line in @fig:rdf-parts, and their spread is the grey band. The two ways give nearly the same curve. (We have read the paper of 2025 in part. What we say of the one from 1973 comes from there.)

::: check chk:rdf-soft-ring
1. @fig:rdf-check-soft-ring has two pictures from water, at 293 K and at 244 K. The second is water that stayed liquid far under its freezing point. Which picture is which?
2. A liquid is warmed, and its neighbours go apart. Does the ring go inwards or outwards?
3. Why does a liquid give no single points, however long you wait?
:::

::: figure fig:rdf-check-soft-ring {fig=p6-11-check-soft-ring width=1}
For the first question. The darkness of both pictures follows the measured curves of [@benmorewater2019].
:::
