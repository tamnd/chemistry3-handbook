---
title: Problems
---

Where nothing else is said, a cell has 1 fL, one molecule in it is 1.66 nmol/L, there are 4.6 million wrong places, and the polymerase binds weakly. All cells and genes without a source are invented for this page.

## First steps

::: exercise exr:swi-broken-parts {level=1 kind=context views=true}
::: figure fig:swi-problem-curves {fig=b3-10-problem-a-curve-with-no-end width=1}
How far the gene is open against the sugar, for four cells. Cell 1 is whole, and each of the others has one changed part. Invented for this page.
:::

1. In which cell is the repressor missing, or its place broken?
2. In which cell has the repressor lost its pocket?
3. The curve of cell 4 comes to no end on the page. Which part is changed, and in what way?
4. Draw what you would see for cell 1 if it had ten times as many repressors.
:::

::: exercise exr:swi-five-copies {level=1 kind=computation}
A repressor holds its place with $K_\mathrm{R} = \qty{1}{nmol/L}$. Leave the wrong places out.

1. A cell has 5 copies. For which share of the time is the place free?
2. How many copies does a cell need to bring this share down to 1 percent?
3. A larger cell of 3 fL has 5 copies. Which share is free there?
:::

::: exercise exr:swi-half-the-cell {level=1 kind=computation}
The same repressor in a small cell of 0.5 fL with 2 copies.

1. What is the concentration, and for which share of the time is the place free?
2. How many copies does a cell of 1 fL need for the same share?
3. A cell of 1 fL with 4 copies divides into two halves of 0.5 fL. By chance one half gets 3 copies and the other one 1. Find the free share in both.
:::

::: exercise exr:swi-which-way {level=1 kind=context views=true}
A student draws the milk sugar operon with six arrows. A plus says "more of this makes more of that", and a minus says "more of this makes less of that".

| Arrow | From | To | Sign |
| :---: | --- | --- | :---: |
| a | copying | door and splitting enzyme | + |
| b | door | milk sugar in the cell | + |
| c | milk sugar in the cell | allolactose | + |
| d | splitting enzyme | allolactose | + |
| e | allolactose | repressor that holds | + |
| f | repressor that holds | copying | − |

1. Which sign is wrong? Draw the six arrows as a ring with the right signs.
2. Go once round the ring and multiply the signs. What does the result say about a cell that has begun to open?
3. What would the cell of the student do when milk sugar comes?
:::

## Two ideas at once

::: exercise exr:swi-how-often {level=2 kind=estimation}
A cell has 10 copies of the repressor, with $K_\mathrm{R} = \qty{1}{nmol/L}$. A repressor stays 5 minutes on average, and the cell divides after 40 minutes.

1. For how many minutes of a life of 40 is the place free, all in all?
2. How long is one free spell on average, and how many are there?
3. While the place is free, a polymerase starts about once in a minute. How many starts are there in one life?
4. For events by chance with a mean of $m$, none happens with the probability $\mathrm{e}^{-m}$. Which share of the cells never starts in 40 minutes?
:::

::: exercise exr:swi-weights-from-picture {level=2 kind=computation views=true}
A gene has three states: empty with the weight 1, polymerase with 0.05, and repressor with 4.

1. Draw a strip of 10 cm and divide it among the three states.
2. Compute the fold change with the exact form and with the short form of @eq:swi-fold-change.
3. The cell makes twice as many repressors. Draw the new strip, and find the new fold change.
4. Which state gave up most of its strip?
:::

::: exercise exr:swi-why-its-own {level=2 kind=context}
The sugar in the pocket of the repressor is allolactose, and the splitting enzyme makes it.

1. A cell has a broken gene for the splitting enzyme, and all other parts are whole. It gets milk sugar. Does the operon open?
2. The same cell gets a little allolactose from outside, and it can get in. What happens now?
3. A cell has a broken door. What happens with milk sugar?
4. Why is a switch without any leak of no use here?
:::

::: exercise exr:swi-one-ten-hundred {level=2 kind=computation}
A place is better than a wrong one by $14\,RT$.

1. Find the weight and the fold change for 1, 10 and 100 repressors.
2. Draw the three points on two scales in steps of ten, and add the line.
3. How many copies halve the gene?
4. From where on does ten times as many copies turn the gene down ten times further?
:::

::: exercise exr:swi-never-lets-go {level=2 kind=context views=true}
A repressor holds its place as well as ever, but its pocket is closed for good.

1. Draw the four cases of @fig:swi-helper-and-brake for this cell.
2. The cell lives in a broth with milk sugar and nothing else to eat. What happens?
3. Another cell has a broken promoter. Both make almost no enzyme. How could you tell them apart if you could change the number of repressors?
:::

::: exercise exr:swi-second-place {level=2 kind=computation}
With the main place and nothing else, ten repressors turn the gene down 20 times. With all places it is 1000 times.

1. By how many $RT$ does the loop make the holding state better? How many kJ/mol are this at 37 °C?
2. With one extra place lost, the gene is turned down 400 times. How many $RT$ does the lost place cost?
3. The free pair of hands acts like 526 copies. What is their concentration?
4. In which volume is *one* pair of hands that concentrated? Give the radius of a ball of this volume, and compare it with a hundred base pairs of DNA, 34 nm.
:::

::: exercise exr:swi-flat-end {level=2 kind=data}
Place A holds the repressor better than B and C. Two groups measured it with two methods [@razomejia2018; @garcia2011].

| Hands | Share, first method | Hands | Share, second method |
| ---: | ---: | ---: | ---: |
| 22 | 0.0400 | 22 | 0.0389 |
| 60 | 0.0135 | 59 | 0.0089 |
| 124 | 0.0080 | 124 | 0.0047 |
| 260 | 0.0068 | 225 | 0.0028 |
| 1220 | 0.0049 | 1213 | 0.0015 |
| 1740 | 0.0072 | 1735 | 0.0011 |

1. Show that hands times share must be a constant when the weight is large.
2. Compute this product for all lines. How far does each set follow the rule?
3. A constant rest of 0.005 is added to each true share. Take it off the first column. Does the rule hold better?
4. Which one would you trust at 1740 hands, and what would you measure to be sure?
:::

## A long evening

::: exercise exr:swi-three-states {level=3 kind=derivation}
1. Derive the exact fold change for three states with the weights 1, $w_\mathrm{P}$ and $w_\mathrm{R}$.
2. Bring it into the form
$$ \frac{1}{1 + w_\mathrm{R}/(1 + w_\mathrm{P})} . $$
3. Say in words what a strong promoter does to a repressor.
4. Take $w_\mathrm{R} = 7.1$. How large is the fold change for $w_\mathrm{P} = 0.05$ and for $w_\mathrm{P} = 1$?
:::

::: exercise exr:swi-noise-of-few {level=3 kind=estimation}
The number of repressors differs from cell to cell. Assume that it is spread by chance around a mean $m$, so that a cell has none with the probability $\mathrm{e}^{-m}$.

1. How many of a billion cells have no repressor when the mean is 10? And when it is 3?
2. A cell with exactly 10 copies divides, and each copy goes left or right like a coin. How often does one of the two halves get nothing?
3. The same with 4 copies.
4. From which number of copies on would you call a switch safe against chance? Give your reason.
:::

::: exercise exr:swi-steepest {level=3 kind=derivation}
A gene is free for the share
$$ f = \frac{1}{1 + w/(1 + x)^m} , $$
with $m$ locks on the repressor and a large weight $w$.

1. Take $x$ much larger than 1. Show that the slope of $f$ against $\log_{10} x$ is $m \ln(10)\, f\,(1 - f)$.
2. Where is it steepest, and how steep is it for one lock and for two?
3. By which factor must the sugar rise to bring $f$ from 10 to 90 percent?
4. In @fig:swi-one-lock-two-locks the factors are 95 and 14. Why are they larger?
:::

::: exercise exr:swi-does-it-learn {level=3 kind=context}
Someone says: "The cell has learned that the enzyme helps it to live on milk sugar. That is why it makes it."

There is a sugar that fits the pocket of the repressor and that no enzyme of the cell can split.

1. What will the cell do with this sugar, if the switch is only a matter of binding?
2. What will it do, if it makes the enzyme because the enzyme is of use?
3. Plan the test on paper: which cases do you compare, and what do you measure?
4. The enzyme is made, and it is of no use. What does the cell lose by this, and what follows when it goes on for many generations?
:::
