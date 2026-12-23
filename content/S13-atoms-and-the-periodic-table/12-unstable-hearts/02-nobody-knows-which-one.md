---
title: Nobody knows which one
---

Now we open the box of the prediction. @fig:dec-sixteen-atoms-four-runs has four boxes, and each of them starts with 16 atoms. The half-life is one hour.

::: figure fig:dec-sixteen-atoms-four-runs {fig=s13-12-sixteen-atoms-four-runs width=1}
Four runs with 16 atoms each. A ring with a dot is an atom that has decayed. A computer program chose the decays by chance.
:::

After two hours 2, 2, 3 and 5 atoms are left. Not one of the four boxes has exactly four. So the last answer was right: exactly four atoms are left in less than one box of four. But the number is mostly somewhere near four. In 86 of 100 boxes it lies between 2 and 6.

This picture is wrong about the atoms of a real sample. They do not sit in rows, and there are far more of them. It is right about the chance.

Look at the places too. In each box other atoms have gone. Can somebody say in advance which one is next? No, and better instruments do not help. Two nuclei of francium-223 are alike in everything that can be measured. One of them decays now, and the other one an hour later.

## An atom has no age {#sec:dec-no-age}

A person of 90 has fewer years to come than a child. An atom is different, as @fig:dec-atom-has-no-age shows.

::: figure fig:dec-atom-has-no-age {fig=s13-12-atom-has-no-age width=1}
Two atoms of francium-223. One was made a minute ago, and the other one is two hours old. For the next 22 minutes both have the same chance.
:::

The old atom is not tired, and nothing in it is worn out. A die is the same. After five throws without a six the next throw is still one in six. The die does not remember.

::: misconception mis:dec-atoms-age (An old atom is nearly used up)
*"After one half-life, half of the nucleus has decayed. After two it is gone."* Many students say this about a single nucleus, in schools and at universities [@hull2026]. But a nucleus does not decay bit by bit. It is whole until the moment when it changes. The half-life says nothing about how far a nucleus has got. It says how large the chance is. @sec:dec-no-age shows two atoms of different age.
:::

## Many atoms make a clock {#sec:dec-many-atoms}

If one atom is pure chance, how could Perey measure 21 minutes? She had many atoms. @fig:dec-twenty-atoms-two-thousand shows what many atoms do.

::: figure fig:dec-twenty-atoms-two-thousand {fig=s13-12-twenty-atoms-two-thousand width=1 interactive=decay-at-will}
The share that is left, for 20 atoms and for 2000 atoms. A computer program chose the decays by chance. The thin line is the rule: half is left after each half-life.
:::

Twenty atoms make rough steps. They are a bad clock. Two thousand atoms already follow the smooth line. With a million atoms, about 500,000 are left after one half-life. Chance seldom changes this number by more than 1000. The grain of radium in a watch has far more atoms than that. Chance has not gone away. It has only become too small to see.

::: informal (In this book we say)
The *[half-life]{.idx}* is the time after which half of the atoms are left, in the mean of many cases. (Mean is another word for average.) Its sign is $T_{1/2}$. Each isotope has its own.
:::

@fig:dec-half-and-half-again shows what this does to a sample, step by step.

::: law law:dec-half (Half and half again) {evidence=lab:dec-1900}
After each half-life half of what was there is left. After $n$ half-lives the share $(1/2)^n$ is left. The number $n$ need not be a whole number.
:::

::: lean law:dec-half
**A computer checked this.** Lean checked that the law holds for every time, also between two whole half-lives. Three things went in as they are. An atom has no age, the share that is left changes without a jump, and it never becomes zero. The share is a mean of many cases. How many atoms are left in one box is up to chance.
:::

::: figure fig:dec-half-and-half-again {fig=s13-12-half-and-half-again width=1}
What is left after 0, 1, 2, 3 and 4 half-lives. Each bar is half as high as the one before it.
:::

::: misconception mis:dec-two-half-lives (After two half-lives nothing is left)
*"Half goes in the first half-life, and the other half goes in the second."* Look at the third bar of @fig:dec-half-and-half-again. In the second half-life only half of the *rest* goes, so a quarter stays. Then an eighth stays, and so on. After ten half-lives one part in a thousand is still there. A study with 157 students of 15 and 16 years found wrong ideas about the half-life too [@tekin2006]. @lab:dec-1900 has a real gas on which you can test this.
:::

::: example ex:dec-how-much-is-left (How much francium is left?)
You have francium-223 with $T_{1/2} = \qty{22.0}{min}$. What share is left after one hour? How many half-lives are that?
<!-- chb:allow U003 n is a count of half-lives here -->
$$ n = \frac{\qty{60}{min}}{\qty{22.0}{min}} = \qty{2.73}{} $$
This is not a whole number. After two half-lives 25 percent is left, and after three 12.5 percent. So the answer lies between them. The button for powers on a calculator gives it:
$$ \left(\tfrac{1}{2}\right)^{\qty{2.73}{}} = \qty{0.151}{} $$
About 15 percent is left. Three hours are 8.18 half-lives. Then the share is 0.0034, about 3 atoms of 1000.
:::

::: example ex:dec-iodine (When is the iodine gone?)
Doctors use iodine-131 against some illnesses of the thyroid, a gland in the neck. Its half-life is 8.03 days [@iaealivechart2026]. After 24 days three half-lives have passed, all but a little:
<!-- chb:allow U003, N004 n is a count of half-lives here, for another case -->
$$ n = \frac{\qty{24}{d}}{\qty{8.03}{d}} = \qty{2.99}{}, \qquad \left(\tfrac{1}{2}\right)^{\qty{2.99}{}} = \qty{0.126}{} $$
About 13 percent is left. After 80 days $n$ is close to 10. Then one part in a thousand is left. "Gone" is never the right word, but there comes a time when it is little enough.
:::

## Read a half-life from a curve {#sec:dec-read-a-half-life}

A curve gives you the half-life without any formula. @fig:dec-read-a-half-life shows how.

::: figure fig:dec-read-a-half-life {fig=s13-12-read-a-half-life width=1}
Two ways to read the same half-life. Start wherever you like, and go down to half of the height.
:::

Choose a point on the curve and read its height. Go down to half of this height. The time between the two points is the half-life. Now start at another point. The time is the same again. This is the sign of a decay, and a curve that does not do this is something else.

Half-lives differ enormously from each other. @fig:dec-half-lives-on-a-line needs a scale where each step makes the time a hundred times longer.

::: figure fig:dec-half-lives-on-a-line {fig=s13-12-half-lives-on-a-line width=1}
The half-lives of twelve isotopes. From one mark to the next the time is a hundred times longer. Values: [@iaealivechart2026].
:::

Compare two samples with the same number of atoms. The one with the short half-life has more decays in each second, but it is soon weak. The one with the long half-life is weak from the start, and it stays so for a long time.

::: check chk:nobody-knows-which-one
1. A sample has 800 atoms with a half-life of 10 minutes. About how many are left after 30 minutes?
2. An atom of radium has waited for 1600 years and has not decayed. What is its chance to decay in the next 1600 years?
3. You read 60 at the start of a curve, and 30 after 5 minutes. After 10 minutes you read 28. Can this be the decay of one isotope?
:::
