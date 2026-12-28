---
title: Four solids, three liquids and a ruler
---

**A lab on paper.** You need a ruler, a calculator and the pictures and tables below, or a spreadsheet and the file `data/P8/four-solids`. The pictures and the angles are from an open data set of a laboratory that makes instruments for contact angles [@saini2026]. We measured the widths and heights in the pictures. No second person has checked them yet.

## The question {#sec:wtn-ask-four-solids}

A machine draws two lines on a photograph and prints an angle with a decimal. Would a ruler find the same? And if water has a larger angle than another liquid, does the solid hold the water less?

::: figure fig:wtn-six-drops {fig=p8-03-six-drops width=1}
Six drops with the needle still in them. Below each foot you see the mirror image of the drop in the plate. The blue lines and numbers are from the laboratory. Photographs: G. S. Saini and the Droplet Lab Research Team [@saini2026], CC BY 4.0.
:::

::: lab lab:wtn-four-solids (A ruler against a machine) {kind=data data=P8/four-solids materials=none}

The first table has the angles of three liquids on four solids. Each number is the mean of two or three pictures at 22 °C. "In front" means that liquid was running into the drop, and "behind" means that it was drawn out. Where the table says "none", we took no such number from the data.

| Solid | water, in front | behind | glycerol, in front | behind | ethylene glycol, in front | behind |
| -------------- | -------- | -------- | -------- | -------- | -------- | -------- |
| Teflon | 107.2° | 87.6° | 102.0° | 80.0° | 81.8° | 56.6° |
| nylon | 91.0° | 52.5° | 75.2° | none | 57.0° | none |
| acrylic glass | 77.6° | 60.7° | 77.8° | 55.3° | 54.9° | 37.1° |
| glass | 43.7° | none | 53.1° | none | 27.7° | none |

The tensions are 72.5 mN/m for water, 63.4 for glycerol and 48.4 for ethylene glycol [@dropletlabtensions2026].

**Your work.**

1. In each picture of @fig:wtn-six-drops, measure the width $w$ of the foot and the height $h$ of the drop above the foot, in millimetres on the page. Compute the angle from @eq:wtn-cap.
2. Compare each result with the mean of the two numbers in the picture. Is the difference sometimes plus and sometimes minus?
3. Name one cause that makes the ruler too low for every drop.
4. Compute the work of adhesion for all twelve pairs, with the angles in front (@eq:wtn-adhesion).
5. Look at the four works for each liquid, and at the three works for each solid. Which of the two groups lies closer together?
6. Water shows 107° on Teflon and ethylene glycol 82°. Does Teflon hold the ethylene glycol more strongly? Answer with your numbers, and compare them with the hold of each liquid on itself.
7. A drop of water and a drop of ethylene glycol hang on a Teflon wall. Both have a foot of the same width. Which one is held more strongly (@eq:wtn-hold)?

:::

Do your own work first. The rest of the page has our results.

## Compare {#sec:wtn-compare-four-solids}

| Picture | our width and height, pixels | from the ruler | lines of the laboratory | difference |
| ------------------------ | -------- | -------- | -------- | -------- |
| water on Teflon | 697, 366 | 93° | 109° | −16° |
| ethylene glycol on Teflon | 619, 226 | 72° | 82° | −10° |
| water on acrylic glass | 672, 245 | 72° | 78° | −5° |
| water on nylon | 577, 253 | 83° | 90° | −7° |
| water on glass | 690, 115 | 37° | 43° | −6° |
| ethylene glycol on glass | 1017, 105 | 23° | 27° | −4° |

Table: The pixels are those of the pictures at their first size, and not of this page. Only the ratio counts.

**The ruler is always too low.** An error of the hand would go both ways. This one goes one way, so it has a cause. The weight presses the drops flat (@fig:wtn-weight-flattens), and a flat drop is no piece of a ball. The needle does its part, for it holds up a little water or draws some of it in. We cannot say how large each part is, because the pictures have no scale.

**Where do they agree best?** The smallest difference is with ethylene glycol on glass. But look at the numbers as shares: 4° of 27° is more than 5° of 78°.

::: figure fig:wtn-work-of-twelve {fig=p8-03-work-of-twelve width=0.95}
The work of adhesion of twelve pairs. Each row is a solid, and each mark is a liquid. The three marks lie close together on Teflon, and far apart on glass. Computed from means of [@saini2026].
:::

| Work of adhesion, mJ/m² | water | glycerol | ethylene glycol |
| -------------- | -------- | -------- | -------- |
| Teflon | 51 | 50 | 55 |
| nylon | 71 | 80 | 75 |
| acrylic glass | 88 | 77 | 76 |
| glass | 125 | 101 | 91 |
| hold on itself, $2\gamma$ | 145 | 127 | 97 |

**The solid sets the work.** On Teflon the three liquids need 50 to 55 mJ/m², nearly the same. For one liquid the work goes from 51 to 125. So the work of adhesion belongs mostly to the solid, at least for these three liquids.

**And what is the angle, then?** Teflon holds both liquids equally well. But the water holds itself with 145 and the ethylene glycol with 97. The share is 35 % for the one and 57 % for the other, and the angle shows only the share (@eq:wtn-share). *Water stands high on Teflon because water holds on to water, and not because Teflon pushes it away.*

**On the wall.** For water the bracket in @eq:wtn-hold is $0.042+0.296 = 0.338$, and for ethylene glycol $0.550-0.143 = 0.408$. Times the tension this is 24 and 20 mN/m. The water is held a little better, although it "does not wet" the wall.

## If your numbers are strange {#sec:wtn-strange-rulers}

| What you see | What it may be |
| ------------------------------ | ---------------------------------------- |
| angles that are twice as large as ours | you have measured down to the end of the mirror image; the foot is where the blue lines begin |
| the angle of the first drop is above 100° | you have taken the widest place of the drop and not the foot, or the reverse; try both |
| works above 145 mJ/m² for water | the cosine was taken of the angle in another unit |

## Change one thing {#sec:wtn-change-the-liquid}

The data set has a fourth liquid, silicone oil. On Teflon it had an angle of 24°, and on the three other solids it ran out flat. Its tension is not in our table. Assume that the work on Teflon is again near 52 mJ/m². Which tension follows from the angle? (You should get 27 mN/m.) Then look for the tension of a silicone oil in a data sheet, and see how good the guess of one work for all liquids is.
