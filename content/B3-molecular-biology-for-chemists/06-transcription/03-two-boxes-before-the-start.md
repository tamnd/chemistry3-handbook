---
title: Two boxes before the start
---

Back to the library. The machine can sit down on DNA anywhere. DNA has minus charges, the machine has a groove with plus charges, so it sticks a little to every place. It slides, falls off and lands again. Most of the time it sits in the middle of a book, where it has no business.

What makes one place different?

## The beginnings under one another {#sec:trx-beginnings}

You can find it without a laboratory. Take the text before many genes, write the pieces under one another so that the starts stand in one column, and look *down* the columns.

::: figure fig:trx-beginnings {fig=b3-06-beginnings-under-one-another width=1}
Ten beginnings, invented for this page, with their first five letters of message on the right. In two places the columns are not random. The letters that fit the two words are in colour.
:::

First a word about the numbers. The first letter of the message is called +1. The letter before it is −1, and there is no zero. So "−10" is ten letters before the start.

In the figure most columns are a mess of all four letters. But near −10 the letters T, A, T, A, A, T are more common than chance, and near −35 it is T, T, G, A, C, A. *No row of the ten has both words without a mistake.* And yet you see the words, when you look down.

With real beginnings it is the same. Harley and Reynolds collected 263 of them from *E. coli* in 1987 [@harley1987]. The most common letters were TTGACA near −35 and TATAAT near −10. In 92 of 100 cases there were 16, 17 or 18 letters between the two words. And three starts of four lay 6, 7 or 8 letters behind the second word.

::: definition def:trx-promoter (Promoter) {lean="none: a definition of a word, with nothing to prove"}
A **promoter** is a piece of DNA before a gene at which an RNA polymerase binds and begins. Its place and its direction decide where the message starts and which strand is read.
:::

The two words are called the −35 box and the −10 box. The second one has the name of the man who described it in 1975, David Pribnow. The two words are written on the printed strand, and they are read as a pair with a fixed distance. So they also give the machine a direction. If you turn a promoter round, the machine walks the other way and reads the other strand.

## How good is a place? {#sec:trx-letter-heights}

"Has the box" or "has not the box" is too coarse. Look at the shares. For the −10 box the letters were found with these shares [@wikipediapribnow2026]:

::: figure fig:trx-letter-heights {fig=b3-06-picture-of-letters width=1}
How often each letter of the word TATAAT stands at its place in front of the genes of *E. coli*. The dashed line is what chance would give.
:::

The first two letters and the last one are the faithful ones. The three in the middle are there in only about half of the beginnings. How many beginnings have all six? If the letters did not depend on each other, it would be

$$ \qty{0.82}{} \times \qty{0.89}{} \times \qty{0.52}{} \times \qty{0.59}{} \times \qty{0.49}{} \times \qty{0.89}{} = \qty{0.098}{} , $$

one in ten. On average a beginning has 4.2 of the six letters right. *A perfect box is the exception.* Why would a cell live with badly spelled titles? Because the spelling is a volume knob. A place that fits well is found often, and its gene is read often. A place that fits badly is found now and then. A cell does not need the same number of slips from each recipe.

For our own use we make a small ruler. Each letter that fits brings points, one for each ten percent of its share, rounded: 8 for the first T, 9 for the A, then 5, 6, 5 and 9 for the last T. A perfect box has 42 points.

::: check chk:trx-score-a-place
::: figure fig:trx-check-score {fig=b3-06-check-score-a-place width=1}
The points for the letters of the −10 box, and three places from an invented gene.
:::

1. How many points do the places a, b and c have?
2. Which has more letters that fit, b or c? Which has more points?
3. The three places compete for the same machine. In which order would you bet on them?
:::

## Not at all rare {#sec:trx-by-chance}

Time for your prediction. How often does TATAAT stand in the text by *chance*?

At each place there are four letters to choose from. So the first letter fits in one case of four, the first two in one of 16, and all six in one of $4^6 = 4096$. The signal may stand on either strand. So you count the letters of both strands, and divide:

$$ \text{chance places} = \frac{\text{letters on both strands}}{4^n} . $$ {#eq:trx-chance-matches}

::: example ex:trx-chance-boxes (A bag of false titles)
*One box.* The two strands of *E. coli* have $2 \times 4.64 = 9.28$ million letters. So we expect

$$ \frac{\qty{9.28}{} \times 10^6}{4096} = 2266 $$

places that read TATAAT and mean nothing. The right answer of the prediction was *about 2000*.

*Two boxes.* Now ask for all twelve letters, with exactly 17 letters between the words. That is $9.28 \times 10^6 / 4^{12} = 0.55$ places. If a distance of 16 or 18 will do as well, it is three times as many, 1.7.

*Check.* From six to twelve letters the number falls by a factor of 4096, and $2266/4096 = 0.55$.

*Back.* One box is far too little for 4288 genes. Two perfect boxes would be enough to be safe. But the real boxes are not perfect. If you allow two or three mistakes, chance places come back in crowds. The lab of this chapter shows it on a single page.
:::

The sum treats the text as a random one, with the four letters equally common. In *E. coli* that is nearly so. In a text with much A and T there would be more places like TATAAT than the formula says.

::: figure fig:trx-chance-need {fig=b3-06-chance-against-need interactive=chance-against-need width=1}
The number of chance places when a signal gets longer. Each letter more takes away three quarters. The horizontal line is one place in the whole text.
:::

Move along the curve. For *E. coli* the line "less than one place by chance" is crossed between 11 and 12 letters. The human genome has 6.11 billion letters on its two strands. There you need 17 letters. Keep this number in mind, for with six letters you find 1.5 million chance places in it. It is the reason for the fifth section.

## A part that finds and leaves {#sec:trx-sigma}

Who reads the boxes? Not the machine itself. It has five parts that do the writing, and they cannot tell a start from any other place. A sixth part comes and goes. It is called *sigma*, σ, and it is the one that binds to the letters at −35 and −10 [@wikipediasigma2026].

::: figure fig:trx-sigma {fig=b3-06-a-part-that-finds-and-leaves width=1}
The part sigma at work. It finds the two boxes, it helps to open the helix, and after the first letters it comes off. The machine goes on without it.
:::

It is a tidy way to work. A part that holds on to the start must not hold on for ever, or the machine could never leave. So the holder lets go, or at least loosens, when the message is some ten letters long. Before that, there is a time of false starts: the machine makes a short piece of a few letters, drops it, and begins again [@wikipediabacterialtranscription2026]. A machine that cannot get off the starting block is a comforting picture for all of us.

*E. coli* has seven kinds of sigma. The one with the number 70 does the housework, and it reads the two words of this section. The others read other words, for example when the cell gets too hot. If you change the reader, a whole set of other books gets opened. One small part steers hundreds of genes.

## Bind first, then open {#sec:trx-open}

Finding the place is half of the work. The two strands must also come apart, and we said that the first opening has to be paid. By whom?

*The box pays a part.* Look at the word TATAAT once more. It has only A and T. We take the steps from one pair to the next from @law:dna-neighbours, at body temperature and with much salt. The five steps of TATAAT are worth 16.6 kJ/mol. For a box like GCCGGC they would be worth 43.1 kJ/mol. The signal is written in the letters that open most easily, and it stands just where the bubble begins.

*Binding pays the rest.* Sigma and the machine hold on to the open strands better than to the closed helix. So the energy that the binding sets free goes into the opening. No ATP is needed here.

::: figure fig:trx-closed-open {fig=b3-06-closed-then-open width=1}
The road to the start, as a sketch. The heights are not measured values. The machine binds the closed helix, opens it, and begins to write.
:::

So a strong promoter can be strong for two reasons. The machine binds there more often, or it opens the helix there more easily. The share of the time in which the place is taken follows the rule of the pocket and its guest (@eq:hbn-one-seat), and the rest is a race: open and begin, or fall off again.

What do we have now? A blind machine that touches every place, holds on a little longer where some letters fit, and opens where it has held on long enough. *Nobody reads a title. The start is the place where the machine stays.*
