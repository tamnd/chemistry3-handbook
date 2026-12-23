---
title: Two pendulums and carbon dioxide
---

Two equal pendulums hang on a slack string between two chairs. Somebody pulls the first one to the side and lets it go. It swings, and the other one hangs still. After a few swings the second one has begun to move. Its swing grows, and the swing of the first one shrinks. After about half a minute the first pendulum *stands still* for a moment, and the second one has all of the motion (@fig:eig-pendulums). Then everything goes back.

::: figure fig:eig-pendulums {fig=f1-09-pendulums-on-a-string width=1}
Two pendulums on one slack string, at the start and half a minute later. The string carries the motion from one to the other. The swings are drawn along the string, so that you can see them. In the lab the bags swing across it.
:::

Why does the first pendulum stop, when nobody holds it? As long as you follow one pendulum, the motion is hard to understand. The glass of glucose was like this too, before we split it in two parts. Here as well there are two better things to look at.

## Look at the sum and at the difference {#sec:eig-sum}

One fact about swinging comes first. A pendulum that is a little out of its place, by $x$, is pulled back, and the pull is proportional to $x$. So its acceleration, the slope of the slope, is $-\omega_0^2\,x$. The motion that belongs to this rule is a steady swing with the period $2\pi/\omega_0$, and the size of the swing does not matter. Chapter 10 shows why. What counts is the number $\omega_0^2$. A strong pull or a small mass makes it large, and the swing is fast. (For a pendulum the mass drops out, because the pull of the earth grows with it.)

Now the string. When both pendulums are out by the same amount, it does nothing. When one is farther out than the other, it pulls the two together. For equal pendulums the pull depends on the difference $x_1 - x_2$:
$$ \frac{\mathrm{d}^2 x_1}{\mathrm{d}t^2} = -\omega_0^2\,x_1 - \kappa\,(x_1 - x_2), \qquad \frac{\mathrm{d}^2 x_2}{\mathrm{d}t^2} = -\omega_0^2\,x_2 - \kappa\,(x_2 - x_1). $$ {#eq:eig-pendulums}
Neither equation can be solved by itself, because each contains the other pendulum. The number $\kappa$ (kappa) says how strongly the string couples them.

::: derivation der:eig-pendulums (The sum and the difference do not mix)
*Add* the two equations. The parts with $\kappa$ cancel:
$$ \frac{\mathrm{d}^2 (x_1 + x_2)}{\mathrm{d}t^2} = -\omega_0^2\,(x_1 + x_2). $$
*Subtract* the second from the first. Now the parts with $\kappa$ add up:
$$ \frac{\mathrm{d}^2 (x_1 - x_2)}{\mathrm{d}t^2} = -(\omega_0^2 + 2\kappa)\,(x_1 - x_2). $$
Each line contains only one quantity. So the sum is a steady swing with $\omega^2 = \omega_0^2$. The difference is a steady swing as well, a faster one, with $\omega^2 = \omega_0^2 + 2\kappa$.
:::

When both pendulums swing side by side, the difference is zero for all time. When they swing against each other, the sum is zero for all time. These two motions keep their form (@fig:eig-sum-difference). In all others both quantities are at work.

::: figure fig:eig-sum-difference {fig=f1-09-sum-and-difference width=1}
The two motions that keep their form. In the first one the string has nothing to do. In the second one it helps to pull both pendulums back, so they swing faster.
:::

You have seen this before. Write @eq:eig-pendulums as a table that takes the places and gives the accelerations:
$$ \begin{pmatrix} \omega_0^2 + \kappa & -\kappa \\ -\kappa & \omega_0^2 + \kappa \end{pmatrix}\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}, \quad\text{with a minus in front.} $$ {#eq:eig-pendulum-matrix}
It has the shape of @ex:eig-two, with equal numbers on the diagonal and equal numbers beside it. Its eigenvectors are (1, 1) and (1, −1). Its eigenvalues are $\omega_0^2$ and $\omega_0^2 + 2\kappa$, the squares of the two frequencies. The sum and the difference were no lucky idea. The matrix has these directions.

::: definition def:eig-mode (Normal mode)
A **normal mode** is a motion in which all parts swing with the same frequency and go through their places of rest at the same moment. It is an eigenvector of the matrix of the pulls, and its eigenvalue is $\omega^2$.
:::

## Why the swing wanders {#sec:eig-beats}

At the start only the first pendulum was pulled out, let us say by 6 cm. The start is (6, 0), and it is a sum of the two modes:
$$ \begin{pmatrix} 6 \\ 0 \end{pmatrix} = 3\begin{pmatrix} 1 \\ 1 \end{pmatrix} + 3\begin{pmatrix} 1 \\ -1 \end{pmatrix}. $$
Each part goes on by itself, as the two parts of the glucose did. But here nothing fades. Take pendulums of 0.50 m, with $\omega_0^2 = 19.6$ per square second, and a loose string with $\kappa = 0.43$ per square second. Side by side they need 1.419 s for one swing, and against each other 1.389 s. The second mode is a little ahead, and more so with each swing. After 32.7 s the first mode has done 23.0 swings and the second one 23.5. They are half a swing apart. At the first pendulum the two parts now cancel, and at the second one they add up. @fig:eig-beats has the whole story.

::: figure fig:eig-beats {fig=f1-09-beats width=1 interactive=two-pendulums}
The places of the two pendulums for 70 s, after the first one was pulled out. No motion is lost. It goes from one to the other and back in 65 s.
:::

No pendulum decides anything here. Two steady swings with nearly equal times drift apart and come together again. In @lab:eig-pendulums you do it with string and coins, and you predict the time of the exchange from two short measurements.

## Two bonds that share an atom {#sec:eig-co2}

Now put the string away and take a molecule. In carbon dioxide each C-O bond is a spring with the same stiffness $k$. Let $s_1$ and $s_2$ say how much longer than normal the two bonds are. A stretched first bond pulls its oxygen inwards. It pulls the carbon too, and the carbon is an end of the *other* bond. This is the string between the two pendulums, and @fig:eig-co2-table will show it as a number.

::: derivation der:eig-co2 (The two stretches of a chain of three atoms)
Let the atoms sit on a line and count to the right as plus. An acceleration is a force divided by a mass.

*Step 1. The atoms.* The left oxygen feels only the first bond: $+k s_1/m_\mathrm{O}$. The right oxygen feels only the second: $-k s_2/m_\mathrm{O}$. The carbon feels both: $(k s_2 - k s_1)/m_\mathrm{C}$.

*Step 2. The bonds.* The first bond grows when the carbon goes to the right faster than the left oxygen. So subtract the two accelerations:
<!-- chb:allow U003 x and s are the places and stretches of this section -->
$$ \frac{\mathrm{d}^2 s_1}{\mathrm{d}t^2} = \frac{k s_2 - k s_1}{m_\mathrm{C}} - \frac{k s_1}{m_\mathrm{O}} = -k\left(\frac{1}{m_\mathrm{O}} + \frac{1}{m_\mathrm{C}}\right) s_1 + \frac{k}{m_\mathrm{C}}\,s_2. $$
The second bond has the same equation with $s_1$ and $s_2$ exchanged.

*Step 3. The matrix.* Take the minus out in front, as for the pendulums:
$$ \begin{pmatrix} k/m_\mathrm{O} + k/m_\mathrm{C} & -k/m_\mathrm{C} \\ -k/m_\mathrm{C} & k/m_\mathrm{O} + k/m_\mathrm{C} \end{pmatrix}. $$ {#eq:eig-co2-matrix}

*Step 4. The two modes.* It has the same shape again, so (1, 1) and (1, −1) are the eigenvectors, and the eigenvalues are the sum and the difference of its two numbers:
<!-- chb:allow U003 x and s are the places and stretches of this section -->
$$ \omega_\mathrm{s}^2 = \frac{k}{m_\mathrm{O}}, \qquad \omega_\mathrm{a}^2 = k\left(\frac{1}{m_\mathrm{O}} + \frac{2}{m_\mathrm{C}}\right). $$ {#eq:eig-co2-modes}
:::

::: figure fig:eig-co2-table {fig=f1-09-co2-table width=1}
Where the four numbers of the matrix come from. The number beside the diagonal has only the mass of the carbon in it, because the carbon is what the two bonds share.
:::

::: lean der:eig-co2
**A computer checked this.** Lean checked that the sum and the difference of $s_1$ and $s_2$ are two steady swings, with the squares in @eq:eig-co2-modes. For the two pendulums it checked the same. It also checked the whole curve of each pendulum after the first one was pulled out and both started from rest. The model went in as it is: each pull is proportional to a stretch, the three atoms stay on one line, and nothing slows them down. A real bond is only nearly such a spring.
:::

Read the result in @fig:eig-co2-modes. When both bonds get longer together, the carbon is pulled to both sides alike and stays where it is. Only the oxygens move, so only their mass is in the formula. This is the *symmetric* stretch. When one bond gets longer and the other shorter, the carbon goes to and fro between the oxygens. It feels two springs at the same time, and the motion is faster. This is the *antisymmetric* stretch.

::: figure fig:eig-co2-modes {fig=f1-09-co2-modes width=1 interactive=co2-motions}
The two stretching modes of carbon dioxide, with the steps of the atoms drawn much too large. The matrix of @fig:eig-co2-table has them as its two directions.
:::

Three atoms on a line can move in three independent ways, and we have only two. What is the third? All three atoms move to the right with the same speed. No bond changes, nothing pulls, and $\omega^2$ is zero. If you write the matrix for the three places of the atoms, it has 3 rows, and one of its eigenvalues is 0. You will do it in the problems.

## Test the model with a number {#sec:eig-test}

So the answer to the vote at the start is the third one. The bonds are equal, and neither 1333 nor 2349 belongs to a bond. Each number belongs to a motion of the *whole molecule*. There is one line of algebra between "two equal springs" and "two different numbers", and it is the shared carbon.

Does the model also give the right numbers? It has one unknown, the stiffness $k$. One measurement fixes it, and the other one is a test.

::: example ex:eig-co2 (One number in, one number out)
<!-- chb:allow U003 x and s are the places and stretches of this section -->
*From a wavenumber to a frequency.* A wave with the wavenumber $\tilde\nu$ swings $c\tilde\nu$ times in a second, so $\omega = 2\pi c\tilde\nu$. For 1333 cm⁻¹ this is
$$ \omega_\mathrm{s} = 2\pi \times \const[4]{c} \times \qty{1.333e5}{m^{-1}} = \qty{2.511e14}{s^{-1}}. $$

*The stiffness.* One atom of ¹⁶O has the mass 15.995 u, or $\qty{2.656e-26}{kg}$. Then
<!-- chb:allow U003 x and s are the places and stretches of this section -->
$$ k = m_\mathrm{O}\,\omega_\mathrm{s}^2 = \qty{2.656e-26}{kg} \times (\qty{2.511e14}{s^{-1}})^2 = \qty{1675}{N/m}. $$

*The prediction.* The stiffness cancels in the ratio of the two frequencies:
$$ \frac{\tilde\nu_\mathrm{a}}{\tilde\nu_\mathrm{s}} = \sqrt{1 + \frac{2 m_\mathrm{O}}{m_\mathrm{C}}} = \sqrt{1 + \frac{2 \times \qty{15.995}{}}{\qty{12.000}{}}} = \qty{1.915}{}. $$
With one more digit the model says $1.9146 \times \qty{1333}{cm^{-1}} = \qty{2552}{cm^{-1}}$. The measured value is 2349 cm⁻¹, and the ratio is 1.762.
:::

The model is 9 % too high (@fig:eig-model-measured). Is this good or bad? It is good for a model that knows nothing but two masses and one spring. It has the right order, and the right size of the gap. But 9 % is far more than the uncertainty of the measurement. Something is missing.

::: figure fig:eig-model-measured {fig=f1-09-model-and-measured width=0.9}
One measured value fixes the stiffness, and the other one tests the model. The arrow shows the miss.
:::

What is missing is chemistry. A bond is not a spring made of steel. Its stiffness comes from electrons, and the two bonds of $\ce{CO2}$ share some of them. When one bond gets longer, the other one changes as well. You can put this into the matrix with a second constant. A main stiffness of 1547 N/m and a coupling of 128 N/m between the bonds give both measured numbers exactly.

::: pitfall pit:eig-two-for-two (Two constants for two numbers)
"The better model agrees perfectly, so it is right." With two constants you can fit any two numbers, and the agreement says nothing. A test needs a third number that was not used. For carbon dioxide you can get one from a heavier isotope. The springs are the same there, and only a mass is different. A problem at the end of the chapter lets you try it.
:::

There is also a question about the 1333 itself. No line of the gas is exactly there. Light that is scattered by $\ce{CO2}$ shows *two* lines, at 1285 and 1388 cm⁻¹. The table explains them with a coupling between the symmetric stretch and a double step of the bend, and it gives 1333 for the stretch itself [@nistco2vib2026]. Two motions of nearly equal frequency couple and are pushed apart. In @sec:eig-levels you will do this calculation, for two orbitals.

## The motions that the infrared sees {#sec:eig-infrared}

There is one more way for this molecule to swing. It can bend, as in @fig:eig-bend. This is easier than to stretch a bond, and its wavenumber is low, 667 cm⁻¹. The molecule can bend up and down, and it can bend to the front and to the back. These two motions have the same frequency. So there are four modes in all: two stretches and two bends.

::: figure fig:eig-bend {fig=f1-09-bend width=1}
The two bends of carbon dioxide. A cross is an atom that goes away from you, and a point is an atom that comes towards you.
:::

Which of them takes something out of infrared light? The field of the light pulls on charges, so it can only drive a motion that shifts plus against minus. Each bond has a small dipole, with the minus at the oxygen. At rest the two dipoles are opposite and equal, and the sum is zero (@sec:vec-dipole). In the symmetric stretch both change alike, and the sum *stays* zero. In the antisymmetric stretch one grows while the other shrinks. In the bend they are no longer on one line. So the light can drive these two. The table lists 667 as strong and 2349 as the strongest, and the symmetric stretch is not in the infrared at all [@nistco2vib2026]. The number of lines in a spectrum is not the number of bonds, and it is not even the number of modes.

::: check chk:eig-modes
1. Two pendulums start at (4, 4). What will you see after half a minute? And if they start at (4, −4)?
2. Write the start (0, 6) as a sum of the two modes.
3. The string is changed, and $\kappa$ becomes twice as large. Which mode notices it? Does the exchange of the swing become faster or slower?
4. In which of the two stretching modes does the mass of the carbon count? Which wavenumber changes when ¹³C takes the place of ¹²C?
5. Carbon disulfide, S=C=S, has the same shape as $\ce{CO2}$. How large should the ratio of its two stretching wavenumbers be in our model? The atom of ³²S has the mass 31.97 u.
:::

The pendulums and the molecule had a symmetry. Two equal partners gave us (1, 1) and (1, −1) almost without work. A chain of reactions has no such partners. Its matrix is lopsided, and its eigenvectors are too.
