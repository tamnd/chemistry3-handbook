---
title: Read a Series and a Picture
---

**Two labs on paper.** You need this page, a pencil, a ruler and a pocket calculator. There is no source here, no counter and no chamber, and nobody needs one. Nobody has tried the page yet, and no person with training in safety has read it. The first lab takes about an hour, the second half an hour. Both times are guesses.

## The square and the half layer {#sec:rys-lab-series}

@law:rys-inverse-square and @law:rys-attenuation are two curves that both go down. *Can you tell from a handful of counts which is which, and how well do you know the numbers?* Write down a guess first: my half layer will be right to within ______ percent.

::: lab lab:rys-distance-and-lead (Distance and lead) {kind=data data=P10/rys-counts materials=none}

**The counts are invented.** A program computed a true rate and added chance. It is a model of what a school counter would show with a small source of 662 keV photons. The counter ran for 60 minutes in the empty room and found 1460 counts. Then it ran for five minutes at each point.

| Distance, cm | Counts in 5 min | | Lead at 20 cm, mm | Counts in 5 min |
| ---: | ---: | --- | ---: | ---: |
| 10 | 10,189 | | 0 | 2676 |
| 14 | 5298 | | 4 | 1693 |
| 20 | 2657 | | 8 | 1050 |
| 28 | 1319 | | 12 | 709 |
| 40 | 756 | | 16 | 492 |
| | | | 20 | 337 |

1. Compute the background for one minute. Then take it off each rate. This is the net rate.
2. The doubt of $N$ counts is $\sqrt N$. Write the doubt of each net rate beside it. The background is known so well that you can leave its doubt out.
3. *Distance.* Multiply each net rate by the square of the distance. By the law all five products are the same. Are they, within their doubts?
4. *Lead.* Take the natural logarithm of each net rate and draw it against the thickness. Lay the ruler through the points, so that about as many lie above as below.
5. Read the half layer of lead from your line. It is $\ln 2$ divided by the slope.
6. Turn the ruler as far as the bars allow, once steeper and once flatter. The two half layers that you get are the ends of your doubt.

:::

### Compare {#sec:rys-lab-series-compare}

Do your own work first.

The background is $1460/60 = 24.3$ counts per minute. The rest follows:

| Distance | Net rate per min | Rate × distance² | | Lead | Net rate per min | ln |
| ---: | ---: | ---: | --- | ---: | ---: | ---: |
| 10 cm | 2013 ± 20 | 201,000 ± 2,000 | | 0 mm | 511 ± 10 | 6.24 |
| 14 cm | 1035 ± 15 | 203,000 ± 3,000 | | 4 mm | 314 ± 8 | 5.75 |
| 20 cm | 507 ± 10 | 203,000 ± 4,000 | | 8 mm | 186 ± 6 | 5.22 |
| 28 cm | 239 ± 7 | 188,000 ± 6,000 | | 12 mm | 117 ± 5 | 4.77 |
| 40 cm | 127 ± 5 | 203,000 ± 9,000 | | 16 mm | 74 ± 4 | 4.31 |
| | | | | 20 mm | 43 ± 4 | 3.76 |

::: figure fig:rys-lab-result {fig=p10-05-lab-two-lines width=1}
The invented counts, with the background taken off. Left, net rate against distance, both scales in steps of ten, with the line of the square. Right, net rate against the thickness of lead, with the best line. The grey points on the right are the rates before the background was taken off.
:::

- **The square.** Four of the five products agree. The one at 28 cm lies more than two doubts too low. Is there something wrong with it? No. Chance does this to one point in twenty, and we have eleven points here. *Do not throw it out.* You would count once more, if you could.
- **The half layer.** The best line gives 5.6 ± 0.1 mm. The program had put in 5.5 mm, the value of Table E for a narrow beam. With a ruler you should get between 5.2 and 6.1.
- **If you forget the background.** Then the line bends at its lower end, and the best straight one gives 6.5 mm. The background hardly matters at the first point, and at the last it is a third of all counts.

**What can you conclude?** The two laws fit the points, but they were put in. *This lab can show whether you read a line well. It cannot show that nature follows it.* For that you need counts from a real counter, and somebody trained who takes them.

## Who went through here? {#sec:rys-lab-tracks}

@fig:rys-lab-photo is the whole picture of which you saw a part in @sec:rys-tracks. It shows a floor of 45 cm by 45 cm on a mountain, seen at a slant, and the particles come from the sky and from the air [@cloudylabs2014].

::: figure fig:rys-lab-photo {fig=p10-05-lab-read-the-tracks width=1}
Six tracks with letters, A to F. The words that the author had written into the picture are covered, so that you can decide for yourself. Photograph: Cloudylabs, CC BY-SA 3.0, changed.
:::

::: lab lab:rys-read-the-tracks (Who went through here?) {kind=data data=P10/rys-tracks materials=none}

1. Draw a table with a row for each letter, A to F, and with four columns: *length*, *thickness*, *bends*, *who*.
2. Measure each length with the ruler, along the track. Then divide by the length of A. The picture is seen at a slant, so a track at the top is longer in truth than it looks.
3. Write for the thickness: thick, thin, or a chain of single drops.
4. Write for the bends: none, a few, or many.
5. Fill in the last column with *alpha*, *another heavy particle*, *electron* or *cannot be decided*. Give one reason from the first three columns for each.
6. Look at the small hooks along track B. Who made them?

:::

### Compare {#sec:rys-lab-tracks-compare}

| Track | Length, A = 1 | Thickness | Bends | What the author wrote |
| :-- | ---: | --- | --- | --- |
| A | 1 | the thickest | none | alpha |
| B | 8 to 9 | thick | none | proton, with electrons at its sides |
| C | 2 to 2.5 | thin | many | electron of low energy |
| D | 3 | a chain of drops | none | electron of high energy, or a muon |
| E | 2 | thin | a few | nothing |
| F | 1 | a chain of drops | a few | nothing |

- **A and B.** Thick and straight means charged and heavy. A is short and the thickest, as you expect for the charge +2. B crosses most of the floor. It has the charge +1, so it pays less at each atom.
- **The hooks.** They are electrons that B has hit so well that they made short tracks of their own (@sec:rys-pull-in-passing).
- **C and D.** Both are thin. C is thrown about, so it was light and slow. D goes straight on. An electron with much energy can do that, and so can a muon, a heavier relative of the electron. From this picture *nobody can tell the two apart,* and the author does not try.
- **E and F.** The author has given them no name. E looks like an electron of a middle energy. F could be a piece of a longer track that came down at a slant. "Cannot be decided" is a full answer here, and a better one than a guess with a name on it.

**What can you conclude?** From one line you get the size of the charge and a hint at the mass. You do not get the name of the nucleus. For this people need the length as well, and the energy, and many tracks.

### Change one thing {#sec:rys-lab-tracks-change}

- Cover the lower half of the picture. Which particles would you say come from the sky most of the time? Now uncover it. How much did one alpha and one proton change your answer?
- Give the page to somebody who has not read this chapter, with only the four words of step 5. Where do the two of you disagree, and which column is to blame?
