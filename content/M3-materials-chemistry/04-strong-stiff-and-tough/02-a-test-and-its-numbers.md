---
title: A test and its numbers
---

One wire and one weight give one number. To know a metal you have to pull it from the first newton to the last. Let us follow one bar of the class on its way.

## One bar in the machine {#sec:tou-one-bar-in-the-machine}

The bar is flat, 13.5 mm wide and 3.2 mm thick. It is made of a steel with the name 4130. Two marks on it stand 50 mm apart. Its ends sit in two strong grips, and a small gauge is clipped to the middle of the bar, to read how the distance grows there. Then the upper grip starts to move, slowly and evenly. A computer writes down the force and the distance, again and again.

After two and a half minutes the bar is in two. The largest force was 21,000 N, about the weight of a car of two tonnes. Divide each force by the area, 43.2 mm², and each stretch by 50 mm. Now you see what the *steel* did, and not only this bar.

::: figure fig:tou-real-curve-of-steel {fig=m3-04-real-curve-of-steel width=1}
The curve of stress against strain for the second bar of steel 4130. The straight part of @law:tou-hooke is so steep that it looks like a wall. On the right it is drawn again, forty times wider. Data from [@schuster2026].
:::

Most of @fig:tou-real-curve-of-steel is a surprise after the last section. The straight line, the whole law of Hooke, is over before the strain has reached 0.2 percent. Everything to the right of it is a metal that gives way and still holds. For a spring this would be the end of its life. For a car door it is the beginning, because that is how a flat sheet becomes a door.

::: figure fig:tou-build-the-curve {fig=m3-04-build-the-curve width=1 interactive=tou-build-the-curve}
One bar at five moments, and the five points on its curve. On screen you can go through the test step by step.
:::

Go along @fig:tou-build-the-curve with your finger. From a to b nothing can be seen on the bar, and yet the stress has already reached four fifths of its largest value. From b to c the bar grows longer *all along*, and it gets thinner everywhere by the same share. At c something new begins. One place becomes thinner than the rest. It is called the *neck*, and from now on only the neck stretches. At e it tears.

## Where the spring ends {#sec:tou-where-the-spring-ends}

Up to which stress may you load this steel, if it has to come back? You want one number, and the curve does not give it freely. The bend is round. One reader says 320 MPa, another one 350.

People have agreed on a rule. Suppose you take the load off somewhere on the round part. The bar goes back along a line that is parallel to the first one, for the springs between the atoms are still the same. It does not go back to zero. A little strain stays for ever. The rule picks the point where this rest is two in a thousand.

::: definition def:tou-yield (Yield strength) {lean="none: a rule for reading a measured curve"}
The **yield strength** $\sigma_\mathrm{y}$ is the stress after which a strain of 0.2 percent stays when the load is gone. On the curve, draw a line parallel to the straight part, 0.2 percent further to the right. Read the stress where it meets the curve.
:::

::: figure fig:tou-offset {fig=m3-04-offset-of-two-in-a-thousand width=1}
The rule at work. The yield strength of this bar is 364 MPa. The class found 363 MPa with a program of its own.
:::

Why 0.2 percent and not 0.1? There is no reason in nature. It is large enough to be seen and small enough to do no harm in most machines. What matters is that everybody takes the same.

## Where the hill has its top {#sec:tou-the-top}

::: definition def:tou-tensile-strength (Tensile strength) {lean="none: a rule for reading a measured curve"}
The **tensile strength** $\sigma_\mathrm{m}$ is the largest stress of the test, the largest force divided by the cross section at the start.
:::

For our bar it is 486 MPa. After the top the curve falls, although the machine still pulls the bar longer. Does the steel get weaker?

It does not. Look at how we compute the stress: we go on dividing by 43.2 mm², the area before the test. But the neck is thinner. After the test the class measured 29.7 mm² there. The last force was 15,600 N, so the steel in the neck held $15\,600/29.7 = \qty{525}{MPa}$ in its last moment. That is *more* than at the top. The metal got stronger to the end, and the bar got weaker because there was less and less of it.

This is also the reason for the neck. As long as the metal gains strength faster than the bar loses area, each weak place is healed: it stretches a little, becomes stronger, and hands the stretch to its neighbours. At the top the two are equal. After it the thinnest place loses more than it gains, and it has to do all the rest alone.

One more number belongs to the test. Put the two halves together again and measure the distance of the marks. It was 50 mm and now it is 66.0 mm. The *elongation* is 32 percent. It tells how much a metal lets itself be stretched before it breaks. Be careful with it, for the neck counts in it. On a longer piece the same neck is a smaller share (@exr:tou-neck-and-length).

## Eleven bars side by side {#sec:tou-eleven-bars}

Now do the same with all eleven. That is a good evening's work with a pencil, and @lab:tou-eleven-bars shows you how. Here is the result.

::: figure fig:tou-eleven-strengths {fig=m3-04-eleven-strengths width=1}
Yield strength, the open square, and tensile strength, the dot. The longer the line between them, the more the metal hardens on its way. Data from [@schuster2026].
:::

The first question from the start of this chapter has its answer. The strongest bar is the second one of steel 4130. And the numbers of twins lie close together: 405 and 394 MPa for steel 1018, 311 and 261 MPa for aluminium. The three bars of brass have a mean of 361 MPa and scatter around it by 7 percent.

Look at steel 1018 and at copper. Their squares nearly touch their dots. These bars have used up most of their hardening before the test. Perhaps they were rolled cold in the factory. The sheets do not say so, and we note it as a guess.

## The number that will not stand still {#sec:tou-modulus-wanders}

The second question was which bar is the stiffest. You know what to do. The modulus is the slope at the start (@def:tou-young-modulus). So take the readings from the straight part and lay a line through them. *Which readings belong to the straight part?*

::: figure fig:tou-wandering-modulus {fig=m3-04-one-modulus-that-wanders width=1}
The slope at the start of the eleven curves, each one read three times over another range. The red lines are the values that others have measured with care [@wikipediayoungsmodulus2026].
:::

@fig:tou-wandering-modulus is an uncomfortable picture. The first bar of steel 4130 gives 199, 247 or 327 GPa. It depends on the piece of the curve that you trust. Its twin gives 138 to 164 GPa. All steels have a modulus near 200 GPa, so none of these bars can be right by more than luck. Only aluminium behaves.

Nobody made a careless mistake here. The trouble is the size of what has to be measured. Do the sum. At 200 MPa a steel bar has the strain $200/200\,000 = 0.001$. On 50 mm that is 50 µm, less than the thickness of a hair. The gauge on the second bar read 66 µm and the one on the first 44 µm. An error of 16 µm is nothing for a hand and everything for a modulus.

Where can such an error come from?

::: figure fig:tou-why-wrong {fig=m3-04-why-the-modulus-is-wrong width=1}
Three ways to lose or to find a few hundredths of a millimetre.
:::

*The grips.* The files hold a warning. At 200 MPa the *grips* had moved by 1.13 mm, more than twenty times the stretch between the marks. The ends of the bar settle in their teeth, and the frame of the machine is a spring itself. Whoever divides the way of the grips by the 50 mm finds a modulus of about 9 GPa for steel. That is as soft as wood. So the class did well to use a gauge on the bar.

*The blades.* The gauge touches the bar with two blades. If one of them slides by a hundredth of a millimetre, the modulus is wrong by a fifth.

*The bar.* A bar that is a little bent gets straight first. One side becomes longer sooner than the other, and a gauge sits on one side only.

Which of them was it? The sheets do not tell, and we do not know. For a good modulus one needs a finer gauge, on both sides of the bar, and several pulls far below the yield. Or one knocks at the bar and listens: a stiff bar rings higher.

## Which number can you trust? {#sec:tou-which-number}

Compare the two kinds of numbers. The strength needs a force and an area. The force is thousands of newtons, and an error of 10 N does not matter. The modulus needs a stretch of a few hundredths of a millimetre, and an error of a few *thousandths* does. The same class with the same machine gave one number that holds to a few percent and another that is off by half.

::: remark rem:tou-number-and-material (The number of a test)
A test gives the number of a bar, on a day, with a gauge and a rule. To make it a number of the *material*, look for three things: several bars, their scatter, and what the error of the smallest measured thing does to the result.
:::

Even the good number wants some care. The gauge on the bars of steel 1018 stopped near 3 percent, while the marks moved apart by 13 and 14 percent. We think that the necks formed outside the gauge, so it did not see them. If you had only its curve, you would call this steel brittle.

::: figure fig:tou-check-read-the-curve {fig=m3-04-check-read-the-curve width=1}
For check question 1. Two bars of the class, without their names. Data from [@schuster2026].
:::

::: check chk:tou-a-test-and-its-numbers
1. Read from @fig:tou-check-read-the-curve the tensile strength of a and of b, and the strain at which each curve ends. Which bar has the longer way from its top to its end?
2. Somebody loads the bar of @fig:tou-offset up to 364 MPa and takes the load off. What strain stays? How long is the piece between the marks then?
3. Your friend has a sheet with the *way of the grips* and the force, and no gauge. Which of the three numbers, modulus, yield strength and tensile strength, can be trusted most, and which one least?
:::
