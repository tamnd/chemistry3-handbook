---
title: Notes
---

## History

Sums that come closer to a curve with each term are older than calculus in Europe. Around 1400 Madhava worked near Cochin, in the south of India, and he had the series for the sine, the cosine and the angle that belongs to a tangent. His own mathematical texts are lost. We know of them from later writers of the same school. One of them was Jyesthadeva, who wrote a book in Malayalam around 1550 [@oconnormadhava]. It gives a rule for the angle, and the rule comes with a warning: use the smaller one of sine and cosine, or the terms will not vanish. That is a range, stated together with the approximation.

One of these series gives $\pi$:
$$ \pi = \sqrt{12}\,\Big(1 - \frac{1}{3\times3} + \frac{1}{5\times3^2} - \frac{1}{7\times3^3} + \dots\Big). $$
Madhava's value was 3.14159265359. We have added the terms again. Two of them give 3.08, five give 3.143, and 21 terms miss $\pi$ by 6 in the twelfth digit after the point. The signs change in turn, so the true value is always between two neighbours, as in @fig:apx-zigzag.

In Europe James Gregory, Isaac Newton and others found such series again. Brook Taylor printed the general rule in 1715, and it was named after him only about seventy years later [@oconnortaylor].

The loss of digits became an everyday matter with computers. David Goldberg wrote an article about it in 1991 for people who write programs [@goldberg1991]. It treats the quadratic formula, with the same cure as in @sec:digits-that-die.

## One open question

"The short formula is allowed when less than 5 percent has split." Many books of chemistry have this rule, and @ex:apx-rule shows what it does: the error is then below 2.6 percent. But why 5, and not 3 or 10? We made a short search for the first person who wrote it down, and found nobody. The reason that we met most often is that $K_\mathrm{a}$ itself is not known better. For ethanoic acid it is known much better than that. A good reason would compare the error with something. If you know $K_\mathrm{a}$ to 1 percent and measure the pH to 0.01, which limit would *you* choose?

## Where it goes

Chapter 13 takes equations that no trick makes short, and there the tangent becomes a machine that finds a root. In P2, Chapter 8 uses the short formula for weak acids, and Chapter 9 leaves out two small terms at once when it computes a buffer. When you see "neglect" there, ask small beside what.

## Other books

Gilbert Strang's *Calculus* is free to read on the pages of MIT [@strang1991]. The proofs belong to Math 3.0. Volume math3:N1 is planned to have the Taylor series in its Chapter 9, with a bound for the rest after each term. Goldberg's article is free to read too. Its first part needs no more than this chapter.

## Talk about it

1. A map of your town is flat, and the Earth is not. For which journeys is the flat map good enough? What plays the part of the step $\Delta x$ here?
2. Two groups compute the pH of the same vinegar. One uses the short formula and gives two digits after the point. The other solves the quadratic and gives eight. Which report is the better one?
3. "Exact is always better than approximate." Look for one example in this chapter against this sentence, and one from daily life.

And one thing to show, with two calculators. Ask a friend to compute $\sqrt{1.000007} - 1$ on one, and $0.000007/(\sqrt{1.000007} + 1)$ on the other. On paper the two are equal. On the displays they are not. Let the friend say which one is right before you explain it.
