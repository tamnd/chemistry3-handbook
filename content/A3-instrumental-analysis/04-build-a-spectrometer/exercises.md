---
title: Problems
---

One star is a first step. Two stars need two ideas, or a picture. Three stars can take an evening, and each of them has a hint in the solutions. You need a pencil, squared paper and a calculator with sine and tangent. All of them are work on paper. The numbers are invented, unless a problem names a source.

Guess the size of each answer before you compute it.

## First steps

::: exercise exr:grt-orders-of-a-film {level=1 kind=computation}
On the packet of a film you read "300 lines in 1 mm". Light falls straight on it.

1. How large is the spacing in nanometres?
2. At which angle does green light of 550 nm leave the film in the first order?
3. How many orders does green light have on each side? And red light of 700 nm?
4. White light goes from 400 to 700 nm. Show that the first and the second order do not lie on each other, but the second and the third do.
:::

::: exercise exr:grt-longer-box {level=1 kind=computation}
Your friend builds a box with $L = 500$ mm, a slit of 0.5 mm and a film with 500 slits in a millimetre.

1. At which place does the yellow light of sodium stand, 589.3 nm?
2. How many nanometres is a millimetre worth there? Read the place 1 mm farther out and take the difference.
3. How large is the bandwidth? Compare it with a box of 300 mm.
4. The picture in the longer box is darker. Give a reason.
:::

::: exercise exr:grt-band-through-a-slit {level=1 kind=context views=true}
A clear cup of water stands in front of a white lamp. Then a drop of a dye falls in, whose band is only 12 nm wide.

1. Draw three views of what happens. Left: the spectrum that you see in the box, before and after. Middle: the slit, and the pictures of the slit that lie side by side on the scale. Right: the absorbance against the wavelength.
2. In the right view draw the true band and the one that a bandwidth of 12 nm shows.
3. The rule of the tenth: which bandwidth would you ask for?
:::

::: exercise exr:grt-which-is-a-guest {level=1 kind=data}
A machine without a filter reads the lamp of a laboratory from 400 to 1,100 nm. It finds lines at 436, 546, 578, 812, 872 and 1,092 nm.

1. Which of these lines can be guests from the second order? Find the partner of each one.
2. Which line above 700 nm is no guest? How do you know?
3. An orange filter that stops all light below 550 nm goes into the light. Which lines are still there?
4. Now somebody puts the filter *behind* the grating, just before the detector. Is the answer to question 3 another one?
:::

## Two ideas at once

::: exercise exr:grt-two-films {level=2 kind=context}
**What would you pay for?** A shop has two films at the same price, one with 500 slits in a millimetre and one with 1,000. Your box is 300 mm long. The scale can be as wide as the box, 170 mm at most (@fig:grt-problem-films).

::: figure fig:grt-problem-films {fig=a3-04-problem-two-films width=0.9}
For @exr:grt-two-films. The box with its wall for the scale. Where do the colours land with each film?
:::

1. Compute the places of 450, 550 and 650 nm for both films.
2. Compute the bandwidth at 550 nm for a slit of 0.5 mm, for both.
3. Which film do you buy for a red food colour with a band from 450 to 600 nm? And which one to see the yellow pair of mercury in a drawing of a spectrum, 2.1 nm apart?
4. Change one other thing in the box, so that the film with 1,000 slits shows red light, too.
:::

::: exercise exr:grt-flat-bottom {level=2 kind=data}
**Which box?** Somebody measures a colour in water in five strengths, always at the same wavelength, and gets the points of @fig:grt-problem-flat.

::: figure fig:grt-problem-flat {fig=a3-04-problem-flat-bottom width=0.9}
For @exr:grt-flat-bottom. The absorbance that the instrument shows, against the drops in a litre.
:::

| Drops in a litre | 5 | 10 | 20 | 40 | 80 |
| --- | --: | --: | --: | --: | --: |
| Absorbance shown | 0.243 | 0.482 | 0.928 | 1.526 | 1.697 |

1. Which of the five boxes is it: source, sample, selector, detector or number?
2. How large is the share of stray light?
3. Another cup of the same colour shows 1.30. What is its true absorbance, and how many drops are in a litre?
4. Would you trust such a correction for a cup that shows 1.68? Compute the true value for 1.67 and for 1.69 first.
5. A seller offers a detector with one more digit. What do you say?
:::

::: exercise exr:grt-straight-correction {level=2 kind=data}
Take the four differences of @ex:grt-hanoi: −0.04, −0.13, −0.09 and +0.03 nm at 436, 546, 577 and 579 nm.

1. Draw them against the wavelength. Use a large step for the differences.
2. Lay the best straight line through the four points, by eye or with a program.
3. How large are the differences after you subtract this line? Is it better than one single shift?
4. How many marks would you need for a scale that goes through all four points? Would you trust it between 440 and 540 nm?
:::

::: exercise exr:grt-red-cup {level=2 kind=context views=true}
A cup of red water stands before a white lamp, and you look at it through your box.

1. Draw three views: the spectrum that you see, the light of three colours on its way through the water, and the share of the light against the wavelength.
2. Now the lamp is not white but blue, with light between 440 and 480 nm only. What do you see? Draw the first view again.
3. A friend says: "The red water makes the light red." Correct the sentence.
4. The red water lets 2 percent through in the green, no matter how much colour you add. Draw this into the third view and give it its name.
:::

## An evening's work

::: exercise exr:grt-derive-scale {level=3 kind=derivation}
Find the rule for the scale and its slope yourself.

1. Draw the box and show that $\sin\theta = x/\sqrt{x^2+L^2}$.
2. Show that a millimetre of the scale is worth
$$ \frac{\mathrm{d}\lambda}{\mathrm{d}x} = \frac{d}{L}\cos^3\theta . $$
3. Compute it for 450 and for 650 nm in a box of 300 mm, and compare with the table in @sec:grt-the-box.
4. The angles are small. What follows for $\cos\theta$, and why is the scale nearly straight?
5. Solve the rule for $x$. You need it when you want to draw the scale.
:::

::: exercise exr:grt-derive-smallest {level=3 kind=derivation}
Show that $N$ slits in the light can part two wavelengths that differ by $\lambda/(mN)$.

1. For a wavelength $\lambda$ the bright direction of the order $m$ has $d\sin\theta = m\lambda$. Go a little to the side, until the wave from slit $N/2+1$ is half a wavelength more behind the wave from slit 1 than before. Why is it dark there?
2. Show that this first dark direction has $d\sin\theta' = m\lambda + \lambda/N$.
3. A second wavelength $\lambda + \Delta\lambda$ has its bright direction exactly there. Write down its rule and find $\Delta\lambda$.
4. Two gratings have 5,000 slits in the light each. One has 500 lines in a millimetre, the other one 1,000. Which one parts lines better in the first order? Which one is wider? Which one spreads the colours over larger angles?
5. In a box with a wide slit the first grating and the second one are *not* equally good. Why?
:::

::: exercise exr:grt-too-dark {level=3 kind=estimation}
You put a cup with much red food colour into the light of your box, and then a cup with twice as much. In the green, at 520 nm, your program shows these values. The table has the shares of the light as well, from the curve of a phone.

| Cup | Lower band, value | Lower band, share | Upper band, value | Upper band, share |
| --- | --: | --: | --: | --: |
| plain water | 195 | 0.546 | 200 | 0.578 |
| much colour | 40 | 0.0212 | 200 | 0.578 |
| twice as much | 38 | 0.0194 | 200 | 0.578 |

1. Estimate the share of stray light from the last row.
2. How high is the roof?
3. Is the first strong cup already "dark enough"? Compute what the second one would show if there were no stray light and the first cup had told the truth.
4. Your phone shows whole numbers only. What does one step of the value mean for the answer to question 1?
5. A friend divides the values and not the shares, 38 by 195. Which stray light does she find?
:::

::: exercise exr:grt-yellow-pair {level=3 kind=data}
In the open file the yellow pair of mercury is 2.23 nm apart, and in truth it is 2.106 nm (@fig:grt-by-eye). This is 0.12 nm too much. Look for the reason. The builders write that one picture covers about 37 nm, that one pixel is 0.012 nm, and that they set the marks by hand, with the lines of the sun [@phanthanh2025].

1. By how many pixels are the two lines too far from each other?
2. By how many percent is the scale stretched between them?
3. Suppose that the whole picture of 37 nm were stretched by this much. How large would the error be at its end? Compare it with the four differences in @ex:grt-hanoi. Can it be so?
4. Now suppose that two neighbouring marks stand 3 nm apart, and that each was set wrongly by 0.1 nm, in opposite directions. By how many percent is the scale between them stretched?
5. What would you tell the builders, and what can you *not* know from the file?
:::

::: exercise exr:grt-box-for-the-pair {level=3 kind=estimation}
How long must a box be so that it shows the yellow pair of mercury as two lines? The film has 500 slits in a millimetre.

1. Guess first: as long as a shoe, as a table or as a room?
2. Two pictures of the slit just touch when the bandwidth is equal to the distance of the lines, 2.106 nm. Find the length for a slit of 0.2 mm and for one of 0.5 mm.
3. To see a dark gap as wide as the lines themselves, the bandwidth must be half of the distance. How long are the boxes now?
4. The two yellow lines of sodium are only 0.597 nm apart. Find the length for a slit of 0.2 mm, just touching.
5. Your phone sees the whole scale from the film. What becomes difficult in a box of one metre?
:::

::: exercise exr:grt-derive-roof {level=3 kind=derivation}
Start from @eq:grt-stray.

1. Show that the reading never goes above $-\log_{10} s$.
2. Turn the equation around, so that the true absorbance stands on one side.
3. For a small share $s$, show that the reading is too low by about $s\,(10^{A}-1)/\ln 10$. Use $\log_{10}(1+u) \approx u/\ln 10$ for small $u$.
4. Compute the loss for $s = 0.01$ and $A = 1$ in this way and compare with the exact value of 0.963.
5. How small must $s$ be so that an absorbance of 2 is read not more than 1 percent too low?
:::

::: exercise exr:grt-advert {level=3 kind=context}
An advertisement says: "Turn your phone into a laboratory! 0.2 nm per pixel, 48 million pixels. Knows each substance." In the small print you find: slit 0.1 mm, film with 1,000 lines in a millimetre, length of the tube 60 mm.

1. Compute how many nanometres a millimetre is worth at 550 nm in this tube.
2. What is the true bandwidth at 550 nm?
3. The first spectrometer on a phone had a slit of about 1 mm between two strips of tape and a film with 1,000 lines in a millimetre, and it reached 5 to 10 nm [@mcgonigle2018]. Is the bandwidth of question 2 a good value beside it?
4. "0.2 nm per pixel" may be true. Why does it still mislead?
5. Two different red food colours can have nearly equal bands. What do you say to "knows each substance"?
6. Write three questions that you would send to the seller.
:::
