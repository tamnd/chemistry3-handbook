---
title: Answers and Solutions
---

## The checks

::: answer chk:sqc-read-the-ladder
1. 5′-TCAGGATNCTAA-3′. The N stands for the letter that you cannot read.
2. The partner letters in the other direction: 5′-TTAGNATCCTGA-3′.
3. Every letter has a stopper, so there must be chains that end there. Most likely they fold back on themselves, run faster than their length allows, and hide under the next stripe below. One reads the other strand too and sees the letter there.
4. Every chain ends at its first G, for there is no other G to take. The lane has one strong stripe at letter 4 and nothing above it.
:::

::: answer chk:sqc-dots
1. Dot 1 reads GATTC, and dot 2 reads CCGAT.
2. Two different texts can lie so close together that the camera takes them for one dot. If they begin with the same letter, the first round looks clean. Or a part of the crowd has fallen out of step. Here the second colour is strong at once, so the first reason is the likelier one.
3. From this round on each dot is read at the place of its neighbour. All reads get wrong letters, or none at all. So the pictures must be laid over each other with care before anybody reads them.
4. A letter without a cap would be built in where it fits, and the next one after it in the same round. These chains would run ahead. And letters that do not fit still compete for the place, which keeps wrong ones out.
:::

::: answer chk:sqc-pore
1. At least seven. If the same word of five letters came twice in a row, you would not see this step.
2. For five steps the word in the narrow place stays the same. So nine equal letters stand in a row, AAAAAAAAA or TTTTTTTTT. But an unusual pause of the motor protein with eight equal letters gives the same picture.
3. It is about 2 nm wide and the hole 0.9 nm. It does not fit.
4. Back to the side from which it came. The phosphates are negative, and the voltage now pulls them the other way.
:::

::: answer chk:sqc-two-orders
1. No. Only one piece can stand between the two R, and this is B. A is the beginning and C is the end.
2. Two: A R B R C R D and A R C R B R D.
3. In text 1 it tells nothing new about the order. In text 2 it decides if it sees both sides of one R, for example the end of B, a whole R and the beginning of C.
4. They tell the letters of R and, from the coverage, about how many R there are: ten times as many reads fall on them as on a piece that stands once. They do not tell the exact number, and not in which of the ten copies a small difference sits.
:::

## First steps

::: answer exr:sqc-read-a-ladder
5′-GCTTAGACCA-3′; the pattern is 5′-TGGTCTAAGC-3′; in the lane of A; there is an H and no OH.
:::

::: solution exr:sqc-read-a-ladder
1. The shortest chain ends with G, the next one with C, and so on: 5′-GCTTAGACCA-3′. The bottom is the 5′ end.
2. Write the partners, CGAATCTGGT, and turn them round: 5′-TGGTCTAAGC-3′.
3. The tenth rung lies in the lane of A. So the last letter is A.
4. At carbon 3′ there is an H and no OH. The chain cannot bind another letter and is finished.
:::

::: answer exr:sqc-three-times-over
$6.1 \times 10^7$ reads; 5.0 percent, 152 million letters; 7.6 million; 20.
:::

::: solution exr:sqc-three-times-over
1. $N = cL/l = 3 \times 3.055 \times 10^9/150 = 6.1 \times 10^7$.
2. $\mathrm{e}^{-3} = 0.050$, and $0.0498 \times 3.055 \times 10^9 = 1.52 \times 10^8$ letters.
3. Now $c = 6$. $\mathrm{e}^{-6} = 0.0025$, and this gives $7.6 \times 10^6$ letters.
4. By $\mathrm{e}^{3} = 20$. New reads fall on read and on unread letters alike, so they always leave the same part of the unread ones in the dark.
:::

::: answer exr:sqc-hundred-letters
One; in 37 percent; 0.1 and 90 percent; about Q22.
:::

::: solution exr:sqc-hundred-letters
1. $100 \times 0.01 = 1$.
2. $0.99^{100} = 0.37$.
3. $100 \times 0.001 = 0.1$ errors, and $0.999^{100} = 0.90$.
4. $(1 - P)^{100} = 0.5$ gives $P = 1 - 0.5^{0.01} = 0.0069$, and $Q = -10 \log_{10} 0.0069 = 21.6$. So 1.6 steps more than Q20 are enough for the better half. To have nine reads of ten without a fault one needs Q30.
:::

::: answer exr:sqc-read-from-above
The letters and their order are right, and the ends are wrong; 3′-ACCAGATTCG-5′; no; it lies at the bottom.
:::

::: solution exr:sqc-read-from-above
1. The student has read the ten letters of the ladder correctly from the top to the bottom. But the top is the 3′ end of the new strand. So only the two ends are wrong.
2. Exchange the 5 and the 3: 3′-ACCAGATTCG-5′. This is the same strand as in @exr:sqc-read-a-ladder.
3. The other strand is 5′-TGGTCTAAGC-3′. It begins with TGG and not with ACC. Reading backwards makes no partners.
4. Where the short chains lie. All chains begin at the primer, with their 5′ end, and the shortest one has stopped nearest to it.
:::

## Two ideas at once

::: answer exr:sqc-e-coli
10.7; 332,000; 211 and 77; 15.4.
:::

::: solution exr:sqc-e-coli
1. $4{,}639{,}221\, \mathrm{e}^{-c} < 100$ gives $c > \ln 46{,}392 = 10.74$.
2. $10.74 \times 4{,}639{,}221/150 = 3.3 \times 10^5$ reads.
3. $4{,}639{,}221\, \mathrm{e}^{-10} = 211$ and $4{,}639{,}221\, \mathrm{e}^{-11} = 77$.
4. $c > \ln 4{,}639{,}221 = 15.4$. This is a mean of one unread letter: some such readings leave none, others two or three. And the sum takes all places as equally easy to read, which they are not.
:::

::: answer exr:sqc-vote-of-seven
$1.9 \times 10^{-4}$; $3.4 \times 10^{-7}$ and $2.7 \times 10^{-3}$; 0.28, 0.0005 and 3.9; the errors are not independent.
:::

::: solution exr:sqc-vote-of-seven
1. At least four of seven are wrong:
$$ \binom{7}{4} \qty{0.05}{}^4 \times \qty{0.95}{}^3 + \binom{7}{5} \qty{0.05}{}^5 \times \qty{0.95}{}^2 + \binom{7}{6} \qty{0.05}{}^6 \times \qty{0.95}{} + \qty{0.05}{}^7 = \qty{1.9}{} \times 10^{-4} . $$
2. The same sum with 0.01 gives $3.4 \times 10^{-7}$, and with 0.1 it gives $2.7 \times 10^{-3}$. The first term counts most: ten times fewer errors in a read make nearly ten thousand times fewer in the vote.
3. Times 1431: 0.28, 0.0005 and 3.9 letters.
4. The powers $0.05^4$ hold when one read knows nothing of the next. With a common weak spot all seven are wrong together, and the vote is as often wrong as one read.
:::

::: answer exr:sqc-two-peaks
At place 8, with 101 together; one copy has A there and the other one G; 15, and about 2 in $10^9$; from there on two peaks in nearly every place.
:::

::: solution exr:sqc-two-peaks
1. At place 8 stand A with 52 and G with 49. Together they are as high as one normal peak.
2. Both copies are patterns in the same glass, half of the chains each. The copies agree at the other places. At place 8 one has A and the other one has G. So this is no error of the machine, and the right answer has *two* letters. What such a difference means, or whether it means anything, the trace does not say.
3. About 15. All 30 from the same copy: $2 \times 0.5^{30} = 1.9 \times 10^{-9}$. With five reads it would be $2 \times 0.5^5 = 0.06$. This is why one place of a person is looked at with many reads.
4. The peaks of the two copies would be shifted by one letter against each other. Two peaks would stand at each following place, except where two neighbours are the same letter by chance.
:::

::: answer exr:sqc-ten-in-a-pore
22 ms and 89 readings; 11 and 9; five letters; no.
:::

::: solution exr:sqc-ten-in-a-pore
1. $10/450 = 0.0222$ s, and $0.0222 \times 4000 = 89$ readings.
2. The slow strand needs $22.2/0.9 = 24.7$ ms, and the program counts $24.7 \times 0.45 = 11.1$ letters. The fast one needs 20.2 ms and gives 9.1.
3. $0.1\, n < 0.5$ gives $n < 5$. Up to four letters the counting is safe, and at five it is at the edge.
4. No. The time is known well enough already, to about one part in 90. The *speed* is what nobody knows.
:::

::: answer exr:sqc-two-thousand-pores
0.94 hours; 28 hours; $3.3 \times 10^6$, the plate with the dots; long reads.
:::

::: solution exr:sqc-two-thousand-pores
1. $2000 \times 450 = 9.0 \times 10^5$ letters in a second. $3.055 \times 10^9/9.0 \times 10^5 = 3400$ s, or 0.94 h.
2. $30 \times 0.94 = 28$ h. Real plates need longer, for pores fall silent and stand empty between two strands.
3. $1.5 \times 10^{11}$ letters in $150 \times 300 = 45{,}000$ s are $3.3 \times 10^6$ in a second. The dots are nearly four times faster.
4. It can read many thousands of letters of one strand in one go, and so it can cross a repeat. It also gives its first letters after seconds, and the dots give whole reads only at the end of the 12.5 hours.
:::

::: answer exr:sqc-close-the-gap
The reads of 700 and of 2000 letters decide; 211 reads that teach nothing about the order; 502 letters.
:::

::: solution exr:sqc-close-the-gap
1. The read of 150 lies inside R, and it could come from any of the three. The one of 400 goes from B into R and says that R follows on B, which was known. The one of 700 begins in B, crosses a whole R and ends in C. The one of 2000 begins in A and crosses R, B, R and a part of C.
2. The last two. Each of them sees what stands *behind* the R that follows on B: it is C and not D. So the first order is right.
3. A read of 150 letters has $500 - 150 + 1 = 351$ places inside one R. At a coverage of 30 one read begins at every fifth letter, for $150/30 = 5$. This gives 70 reads for each R and 211 for all three. You learn the letters of R with great certainty, and nothing about the order.
4. It must have one letter on each side of R: $500 + 2 = 502$. The letter before R tells whether it is the R after A, B or C, if these end with different letters. The letter behind it tells what follows. But a single letter can be a wrong one, and so one wants more on both sides.
:::

::: answer exr:sqc-rare-or-always
One rung; nothing that one can read; the one on the plate; the dots watch when, and the ladder watches where.
:::

::: solution exr:sqc-rare-or-always
1. All chains would end at the first letter: one rung in one lane.
2. In each round nearly all chains of the dot would run on without a stop, as far as they get. Only one in 500 would stop and carry a colour, each of them somewhere else. The dot would glow in all colours.
3. The one on the plate, for the *same* chain must go on in the next round. In the ladder each chain is needed for one single rung and may be finished for good.
4. The dots watch the same chains round after round, so time tells the place of the letter. The ladder mixes all stopped chains and sorts them by length, so the place in the gel tells it.
:::

## A long evening

::: hint exr:sqc-derive-unread
Count the places at which a read must begin to cover the letter. For part 3 write the power as $\mathrm{e}^{N \ln(1 - x)}$ with $x = l/L$, and use $Nx = c$.
:::

::: answer exr:sqc-derive-unread
$\mathrm{e}^{-c}$; with the next step $\mathrm{e}^{-c}\, \mathrm{e}^{-c\,l/(2L)}$; the factor is 0.90; yes.
:::

::: solution exr:sqc-derive-unread
1. The read covers the letter if it begins there or at one of the $l - 1$ letters before it. These are $l$ of $L$ places, all with the same chance. So it misses the letter with $1 - l/L$.
2. For independent reads the chances multiply: $(1 - l/L)^N = \mathrm{e}^{N \ln(1 - l/L)} \approx \mathrm{e}^{-Nl/L} = \mathrm{e}^{-c}$. The mean share of unread letters is this same number, for it holds for every letter.
3. With $x = l/L$ the exponent is $-Nx - Nx^2/2 = -c - cx/2$. The extra factor is $\mathrm{e}^{-cx/2} = \mathrm{e}^{-0.1} = 0.90$. The unread share is 33 percent and not 37. The exact power $0.8^5$ is 0.328, so the two steps are enough here.
4. Yes. The real share at a coverage of 1 is 0.32, and long reads push the number down. But the phage lambda is a line with two ends and not a ring, and its reads have many different lengths. So the factor explains the direction and not the exact number.
:::

::: hint exr:sqc-best-stopper
The chain must pass $n - 1$ letters and stop at the next one. For part 2 set the derivative of $\ln[p(1 - p)^{n-1}]$ to zero.
:::

::: answer exr:sqc-best-stopper
$p = 1/n$; $3.9 \times 10^{-4}$, $7.4 \times 10^{-4}$ and $4.1 \times 10^{-4}$; 2.7 times.
:::

::: solution exr:sqc-best-stopper
1. It passes one letter with $1 - p$, so it passes $n - 1$ of them with $(1 - p)^{n-1}$. Then it stops with $p$. The product is the share.
2. The logarithm is $\ln p + (n - 1) \ln(1 - p)$. Its derivative $1/p - (n - 1)/(1 - p)$ is zero for $1 - p = (n - 1)p$, and this is $p = 1/n$. A chain should stop once, as a mean, on the way to letter $n$.
3. $0.0005 \times 0.9995^{499} = 3.9 \times 10^{-4}$, $0.002 \times 0.998^{499} = 7.4 \times 10^{-4}$ and $0.005 \times 0.995^{499} = 4.1 \times 10^{-4}$. The middle one is the choice $1/500$.
4. The ratio is $(1 - p)^{-490} = 0.998^{-490} = 2.7$, nearly the number $\mathrm{e}$. This is good: a camera sees both rungs well in one picture. With $p = 0.005$ it would be 12.
:::

::: hint exr:sqc-number-of-gaps
First the number of reads, $N = cL/l$. Each read is the last one of its row with the chance $\mathrm{e}^{-c}$.
:::

::: answer exr:sqc-number-of-gaps
About 9000 and 140; a row ends once for each read, and there are fewer long reads; the short ones by a little; repeats.
:::

::: solution exr:sqc-number-of-gaps
1. Short reads: $N = 10 \times 3.055 \times 10^9/150 = 2.0 \times 10^8$, and $N\,\mathrm{e}^{-10} = 9200$ rows. Long reads: $N = 3.1 \times 10^6$, and 139 rows.
2. The unread share is $\mathrm{e}^{-c}$, without the length. But every row has *one* last read, and with long reads there are 67 times fewer reads that could be the last. The gaps are fewer and longer.
3. Long reads at $c = 5$: $1.5 \times 10^6 \times \mathrm{e}^{-5} = 10{,}300$ rows. Short ones at $c = 10$: 9200. So the short reads win by a little, with twice the work.
4. The sum counts any overlap, also one of a single letter, and it knows nothing of repeats. A real row of short reads ends at each repeat that is longer than the read, whatever the coverage is.
:::

::: hint exr:sqc-which-method
Ask three questions for each case. How long is the piece that one read must cross? How sure must one single letter be? How many letters are there in all?
:::

::: answer exr:sqc-which-method
The ladder; the dots; the pore together with the dots; see the solution.
:::

::: solution exr:sqc-which-method
1. *The ladder.* The length of 600 letters fits in one read, the errors are few, and the number of pieces is one.
2. *The dots.* A thousand million letters with a coverage of 30 are $3 \times 10^{10}$ letters, a fifth of what our plate with dots gives. Each short read finds its place in the known text, and thirty voices settle each letter.
3. *The pore* for the length: reads of more than 15,000 letters reach over the repeats and give the order. *Another method*, such as the dots, for the letters, where the reads of the pore share a weak spot.
4. Ladder: poor letters at both ends, so read the piece from both sides. Dots: reads from repeats find several places, or none, so say which part of the text you could not judge. Pore: letters lost in runs, so do not trust the length of a run without a second method.
:::
