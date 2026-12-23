---
title: Notes
---

## History

::: note {for=history}
In 1805 Adrien-Marie Legendre published a book on the orbits of comets. Nine pages at its end were an appendix, and the first four of them gave the method of least squares to the world. He gave little reason for the squares except that the work becomes easy. He also noted that for a single unknown the method gives the mean, as you saw in the first section. Four years later Carl Friedrich Gauss used the method in a book of his own and wrote that he had worked with it since 1795. Legendre was angry, and in 1820 he said so in print. Several historians now believe Gauss, but Legendre published first [@farebrother2023].
:::

Legendre gave one more piece of advice: if a residual comes out too large, drop the point and compute again. How large is too large, he did not say [@farebrother2023]. The question is still with us, and Chapter 10 is about it.

The four sets of Francis Anscombe are from 1973 [@anscombe1973]. We took their numbers from a handbook and did not read his paper.

## One open question

Does the clock of vitamin C keep a straight line? The residuals of the five mixtures could be a bow. With weights, the best line does not start at zero (@sec:fit-unequal-votes). Both could be chance, and ten runs do not decide. It would take more mixtures, below 40 mg and above 170 mg, each of them run several times and in a mixed order. We do not know of anybody who has done it with these mixtures.

## Where it goes

Chapter 6 shows how an uncertainty goes through any formula, and @der:fit-read-back is one case of it. Chapter 7 explains the table of Student. Chapter 10 decides what to do with a rogue. In Chapters 11 and 13 a mean has unequal votes, as the line has in @sec:fit-unequal-votes. Many laws of chemistry are read from the slope of a line, often after a logarithm has made the line straight. Volume P2 did it with the order of a reaction (@sec:fas-how-sure).

## Other books

The handbook of statistical methods by NIST is free on the web. It has the four sets of Anscombe [@nisteda2012], and its data sets for testing software include the 36 pairs of ozone [@nistnorris]. If you want to know if your own program can fit a line, that is the place to test it. Example E18 of NIST's guide does the gas standards with full rigour, in five pages [@possolo2015]. It is harder than this chapter, and after the data lab you can follow most of it.

## Talk about it

1. A newspaper shows a cloud of points with a line through it and writes "strong connection, $r^2 = 0.3$". Which two questions would you ask first?
2. A friend measured six points and left one out, "because it was wrong". The slope now agrees with the book. What do you say, and what should your friend have written down?
3. Is it fair that the last point of a line has a larger vote than the one in the middle? When would you want to change it?

And one thing to show. Draw the five points of the clock on paper, without numbers. Ask three people to lay a ruler where they think the best line is, and mark each answer. Then ask each of them why. Compare the reasons with those of Casey's 33 students (@sec:fit-three-candidates).
