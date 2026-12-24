---
title: Notes
---

## The proof of the floor {#sec:col-proof-of-floor}

Here are the five lines that Section 5 promised. Chapter 2 and Chapter 5 explain the signs, and you can come back after them. We take a wave that depends only on the distance from the nucleus. The chance to find the electron between $r$ and $r + \mathrm{d}r$ is $u(r)^2\,\mathrm{d}r$, and all chances add up to 1. The energy of motion is then $A\int u'^2\,\mathrm{d}r$, where $u'$ is the slope of $u$.

::: derivation der:col-floor (Each part of the wave pays at least a quarter) {lean="none: an integral over an open set of functions; a formal proof is planned nowhere yet"}
A square is never negative:
$$ 0 \le \int_0^\infty \left(u' - \frac{u}{2r}\right)^2 \mathrm{d}r = \int_0^\infty u'^2\,\mathrm{d}r - \int_0^\infty \frac{u u'}{r}\,\mathrm{d}r + \frac14\int_0^\infty \frac{u^2}{r^2}\,\mathrm{d}r. $$
In the middle term $uu'$ is half the slope of $u^2$. Integrate by parts. The ends give nothing. Near the nucleus $u$ goes to zero at least as fast as $r$, and far away it goes to zero too. What is left is $\tfrac12\int u^2/r^2\,\mathrm{d}r$. So
$$ \int_0^\infty u'^2\,\mathrm{d}r \ge \frac14\int_0^\infty \frac{u^2}{r^2}\,\mathrm{d}r. $$ {#eq:col-hardy}
Each piece of the wave pays at least $\tfrac14 A/r^2$ for its own $r$. The whole energy is then
$$ E \ge \int_0^\infty u^2\left(\frac{A}{4r^2} - \frac{B}{r}\right)\mathrm{d}r \ge -\frac{B^2}{A} = -\qty{54.4}{eV}, $$
because the bracket is never below its own lowest value, which is @eq:col-best-energy with $\tfrac14A$ in place of $A$.
:::

A wave that also changes with the direction pays more for the same $r$, so the floor holds for it too.

## History

::: note {for=history}
Niels Bohr knew that his atom of 1913 should shine and fall. He put in a rule that it does not. In his Nobel lecture of 1922 he tells the story himself [@bohr1922]. The time of the fall is a favourite problem of teachers. Kirk McDonald and James Olsen have a clear version on the web, and we checked our formula with it [@olsen2017]. The general proof that a large piece of matter does not shrink came much later than quantum mechanics itself. Elliott Lieb tells it in a review [@lieb1976]. We read its abstract, and not the whole paper.
:::

## One open question

How far does the periodic table go? Our estimate says that something goes wrong near $Z$ = 137. A real nucleus has a size, and this moves the limit up. Where exactly it lies, and if chemistry has any meaning there, is a question for the theory of heavy elements. Nobody has a nucleus with such a charge to look at.

## Where it goes

Chapter 2 gives the wave its equation. Chapter 5 puts a function in the place of the one number $r$ and finds −13.6 eV with no guess. Chapter 6 asks what two electrons do, and why a pebble does not shrink. In Chapter 10 the rule $+1$, $-2$, $-1$ comes back and says something that many books have wrong about the chemical bond. And the reduced mass comes back in Chapters 4 and 5.

## Other books

For a second voice on waves and small rooms, take the chapters on the electron in P1 of this handbook, or the first chapter of any course on quantum chemistry. This chapter takes no number from another textbook.

## Talk about it

1. A friend says: "The atom is stable because Heisenberg forbids the collapse." What is right in this sentence, and what is missing?
2. We took "once round" because we knew the answer. When is it honest to use a factor that you know from elsewhere, and what must you say?
3. A formula agrees with experiment to one part in two thousand. Is this a proof that the idea behind it is right?

And one thing to show: do @lab:col-two-curves with somebody who has never heard of quantum mechanics. Say only that one cost goes up and one goes down. Let your guest find the lowest place, and say afterwards that it was an atom.
