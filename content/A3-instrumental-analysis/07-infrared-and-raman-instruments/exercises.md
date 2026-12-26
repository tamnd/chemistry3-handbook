---
title: Problems
---

One star is a first step. Two stars need two ideas, or a table and a judgement. Three stars can take an evening, and each of them has a hint in the solutions. The red laser gives 15,798 marks for each centimetre of path difference.

## First steps

::: exercise exr:ift-half-a-line {level=1 kind=computation}
Two lines of a gas are $\qty{0.5}{cm^-1}$ apart.

1. How long must the path difference become to part them?
2. How far does the mirror travel for this?
3. How many marks does the red laser give on this way?
4. The detector is read once at each mark, 5000 times in a second. How long does one scan take?
:::

::: exercise exr:ift-two-readings {level=1 kind=computation}
The mirror of a small instrument travels 2.5 mm.

1. What is its finest detail?
2. How many marks of the red laser are there?
3. A wave needs at least two readings (@law:fou-half-the-rate). Which is the largest wavenumber that can be read with one reading at each mark?
4. Somebody wants to measure a band at $\qty{9000}{cm^-1}$ with it. What has to change?
:::

::: exercise exr:ift-three-languages {level=1 kind=data views=true}
Each row of this table is one sample, in three languages. Fill the empty fields. In the first two columns a small drawing is enough.

| The sum on the detector | The spectrum | In words |
| --- | --- | --- |
| a wave that stays equally high to the end | | |
| | two equal lines, $\qty{50}{cm^-1}$ apart | |
| | | a hot lamp with all colours |
| a flash at zero, and at 2.5 mm a small second flash | | |

(For the last row think of a crowd that claps. What kind of crowd is in step again after a while?)
:::

::: exercise exr:ift-where-is-the-line {level=1 kind=computation}
@fig:ift-problem-shift shows the light that comes back from a sample in a green laser.

::: figure fig:ift-problem-shift {fig=a3-07-problem-raman-shift width=1}
For @exr:ift-where-is-the-line. The heights are a model.
:::

1. Which of the three lines is light that has not changed?
2. Compute the Raman shift of the two others in $\unit{cm^-1}$.
3. Why are the two so unequal in height?
4. Where would the line on the long side stand with a laser of 785 nm?
:::

## Two ideas at once

::: exercise exr:ift-one-gas-two-instruments {level=2 kind=data}
The same gas was put into two instruments. @fig:ift-two-travels shows both spectra, made by a model.

::: figure fig:ift-two-travels {fig=a3-07-problem-two-travels width=1}
For @exr:ift-one-gas-two-instruments. The mirror of A made a path difference of 0.1 cm, and the one of B 2 cm.
:::

1. Count the lines in B. How far is it from one to the next?
2. Compute the finest detail of both instruments. Does it explain the two pictures?
3. Which path difference would be just enough to see that there are lines?
4. In the interferogram of B there is a second flash, far from zero. At which path difference? Why did A not see it?
5. A friend has only the spectrum A and writes: "The gas has one broad band." What should the sentence be?
:::

::: exercise exr:ift-comes-and-goes {level=2 kind=data}
**If it were not there.** Somebody measures the same plastic film on five days. On Monday, Wednesday and Friday there are many narrow lines between 1400 and $\qty{1900}{cm^-1}$ and again between 3600 and 3900. On Tuesday and Thursday there are none. On Wednesday they even point the wrong way, as if the film gave light.

1. Which substance is it, and where is it?
2. How can a line point the wrong way?
3. Name an experiment without the film that decides whether you are right.
4. The bands of the film are about $\qty{20}{cm^-1}$ wide. Somebody proposes to stop the mirror earlier, so that the narrow lines disappear. Is that honest? Is it useful?
:::

::: exercise exr:ift-yellow-plastic {level=2 kind=estimation}
**What would you pay for?** A laboratory looks at yellow plastics that glow a little. In one second it counts these photons (the model of @fig:ift-choose-laser):

| Laser | Line | Glow |
| --: | --: | --: |
| 532 nm | 160 | 4000 |
| 785 nm | 34 | 59 |

The line should stand ten times above its noise.

1. The noise is the root of all photons that were counted. How far does the line stand above its noise after one second, for each laser?
2. How many seconds do you need with each?
3. The laboratory has the green laser. The other one costs as much as a small car. It measures five samples a week. What do you say? And if it were a thousand samples a day?
4. What could one try first, for no money?
:::

::: exercise exr:ift-which-box {level=2 kind=context}
**Which box?** Four people have trouble with their instruments. For each say which part you suspect, and which single measurement would show whether you are right.

1. All bands stand $\qty{3}{cm^-1}$ too high near 3000 and $\qty{1}{cm^-1}$ too high near 1000.
2. The whole ground of an infrared spectrum is wavy, with the same distance from wave to wave.
3. In a magnet instrument one of two equal areas is too small by a third. When the pushes come every minute, it is right.
4. In a Raman spectrum of a drop in a brown bottle there is only a high slope.
:::

## An evening's work

::: exercise exr:ift-derive-the-swell {level=3 kind=derivation}
Two colours with the wavenumbers $\tilde\nu_1$ and $\tilde\nu_2$ write the sum $S(\delta) = \cos 2\pi\tilde\nu_1\delta + h\cos 2\pi\tilde\nu_2\delta$.

1. Let $h = 1$. Write the sum as a product of two cosines.
2. Which of the two is the fast wave, and which one is the swelling?
3. Show that the swelling comes back after $1/|\tilde\nu_2 - \tilde\nu_1|$, and not after twice this path.
4. Now let $h$ be smaller than 1. How high is the swelling at its highest, and how high at its lowest?
5. Somebody gives you a sum that swells between 1.4 and 0.6, with 50 µm from one swell to the next. What can you say about the two lines? What can you *not* say?
:::

::: exercise exr:ift-why-it-works {level=3 kind=derivation}
Why does the question "how much of you is in here?" give zero for a wave that is not there? Take $N$ places, numbered $j = 0$ to $N-1$, and waves $c_k(j) = \cos(2\pi k j/N)$ with a whole number $k$ of turns.

1. Show that the sum of $c_k(j)$ over all places is zero, if $k$ is not zero or a multiple of $N$. (A drawing with arrows is allowed.)
2. Write the product $c_k(j)\,c_m(j)$ as a sum of two waves.
3. What follows for the sum of the products if $k$ and $m$ are different? And if they are equal? Let $k$ and $m$ lie between 1 and $N/2 - 1$.
4. Check your result with the strips of @fig:ift-strips.
5. What goes wrong if a wave makes 2.5 turns on the $N$ places? What does this have to do with the feet of a line?
:::

::: exercise exr:ift-a-grating-instead {level=3 kind=estimation}
An instrument with two mirrors measures a gas from 4000 to $\qty{400}{cm^-1}$ with a detail of 0.5, in one minute. The noise comes from the detector.

1. How many places does the spectrum have?
2. Somebody builds an instrument with a grating and a slit, and with the same detector. How long does it take for the same noise, if the mirrors work as well as is possible? How long, if you compare with the simple instrument of @eq:ift-gain-simple?
3. The narrow slit also lets less light through than the round hole of the other instrument. In which direction does this change your answer?
4. Now the detector is so good that only the rain of the photons is left. The lamp fills all places evenly, and the simple mirror instrument is then half as good as the slit. How long does the grating need now?
5. The instruments with a row of a thousand small detectors behind a grating (@sec:ift-pays) look at a thousand places at once. Which advantage is left for the mirrors in the visible?
:::

::: exercise exr:ift-weigh-with-errors {level=3 kind=data}
In @ex:ift-area-weighs we found 14.4 mg. How well do we know it? The two areas are each good to 1.0 %. The mass of the standard is $10.00 \pm 0.05$ mg. The molar masses have no error worth naming.

1. Compute the error of the result. Which part matters most?
2. You measure the areas four times and take the means. What is the error now?
3. Later somebody finds out that the pushes came every 12 seconds. The $T_1$ of the sample is 4 s and the one of the standard 1.5 s. Which mass is the right one?
4. Is this error inside your error of question 1? Would the repeats have shown it?
5. The standard was not dry. It held 2 % of water. In which direction does the result go wrong?
:::

::: exercise exr:ift-best-wait {level=3 kind=derivation}
You have one hour in the magnet, and you look for a weak line. You may push often, and get little each time, or seldom, and get much. The signal of one push is $1 - e^{-t/T_1}$ after a wait of $t$. The noise of the mean goes down with the root of the number of pushes.

1. Show that the ratio of signal to noise after the hour goes like $(1 - e^{-x})/\sqrt{x}$ with $x = t/T_1$.
2. For which $x$ is it largest? You will get an equation that has to be solved by trying.
3. How much of the signal is back after this wait?
4. Compare with a wait of $5\,T_1$. How many times better is the short wait?
5. When would you take the long wait all the same?
:::

::: exercise exr:ift-two-whistles {level=3 kind=context views=true}
Two people whistle, both near the same note. A phone draws the sound over two seconds. It swells and fades five times. (Think it through on paper. Nobody has to whistle.)

1. How far apart are the two notes, in swings per second?
2. Draw three pictures: the sound over time, the spectrum, and two arrows that turn at different speeds. Mark in all three where you see the distance of the notes.
3. Can you tell from the swelling who whistles the higher note?
4. How long must the phone listen at least, to show two lines?
5. One of the two stops for a breath after 0.1 seconds. What does this do to his line?
6. Put the words *mirror*, *path difference*, *wavenumber* and *red laser* in place of the right things in this story. What takes the part of the red laser in the phone?
:::

::: exercise exr:ift-a-planet {level=3 kind=context}
A spacecraft flies round a planet. On board is an instrument with two mirrors. It has no lamp. The warm ground of the planet shines by itself, and above the ground lies a cold gas. (All numbers here are invented.)

1. The path difference goes up to 0.4 cm. The lines of the gas are $\qty{1.6}{cm^-1}$ apart. Will one see them singly?
2. At the place of the gas there is a gap in the spectrum. Explain it.
3. Over a certain region the gap turns into a hill. What has changed down there or up there?
4. On the ground you would measure an empty beam. The spacecraft cannot take the planet away. What can it look at in place of it? Think of two things.
5. The light is faint, and the infrared detector has a noise of its own. Why is a moving mirror a better idea here than a slit?
6. A small moving part is a risk in a flight of ten years. What would you ask the builders?
:::
