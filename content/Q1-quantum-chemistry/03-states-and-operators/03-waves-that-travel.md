---
title: Waves that travel
---

Everything in a box stands. But the electrons of the two slits came from somewhere and flew to the screen. In an electron microscope they run through a tube, all in one direction, at a speed that you can choose. Which function belongs to such an electron?

## A sine will not do {#sec:ope-sine-will-not-do}

Take an electron with the energy 1 eV on a flat floor. Its wavelength comes from @eq:orb-de-broglie in P1, and it is 1.226 nm. So let us write a sine with this wavelength. Its bend divided by its height is right, and it solves the wave equation.

Now square it. The square has hills and nodes, and between two nodes lies 0.61 nm. That would mean that the electron is never found at certain places of its empty tube. Why there? One place in the tube is like any other. The function of an electron that flies freely should have a square that is *flat*.

There is a second fault. Take the mirror image of a sine, and it is a sine again. It has no arrow in it. How would it say that the electron flies to the right?

So we need a wave with a wavelength and with a flat square. With heights that are plain numbers this cannot be done. A wave must go up and down, and its square goes with it. The square can stay flat only if there is a *second* height that is large where the first one is small.

F1 has such a pair. At each place $\cos^2 + \sin^2 = 1$. So give the wave two heights at each place, $\cos kx$ and $\sin kx$, and count the sum of their squares as the chance.

## A row of clock hands {#sec:ope-clock-hands}

Two numbers at each place are one complex number (@def:wav-complex in F1). Draw it as a hand of a clock: the first number to the right, the second one upward. As you walk along the line, the hand turns, and its length never changes (@fig:ope-clock-hands-along-a-line). After one wavelength it has turned once.

::: figure fig:ope-clock-hands-along-a-line {fig=q1-03-clock-hands-along-a-line width=1}
A wave that travels, at one moment. At each place stands a hand. All hands are equally long, and each one is turned a little more than its left neighbour.
:::

By @eq:wav-euler this row of hands is written in one short sign:
$$ \psi = \mathrm{e}^{\mathrm{i}kx} = \cos kx + \mathrm{i}\sin kx, \qquad k = \frac{2\pi}{\lambda}. $$ {#eq:ope-running}

The number $k$ is the *wave number*. It says by which angle the hand turns for each nanometre. With $\mathrm{e}^{-\mathrm{i}kx}$ the hands turn the other way as you walk to the right. So this wave has an arrow, and the two signs are the two directions.

The chance is the square of the length of the hand. For a complex number this is the number times its star:
$$ \lvert\psi\rvert^2 = \psi^*\psi. $$ {#eq:ope-square-with-star}
For $\mathrm{e}^{\mathrm{i}kx}$ it is 1 at each place. The square is flat, as we wanted. For a real function it is the old $\psi^2$.

::: figure fig:ope-travelling-wave {fig=q1-03-travelling-wave width=0.95 interactive=travelling-wave}
The two parts of a wave that travels to the right, and its flat square. On the web page you choose the energy and let the time run.
:::

## The operator that reads the momentum {#sec:ope-momentum}

The momentum of the electron is $h/\lambda$. With $k$ this is
$$ p = \frac{h}{\lambda} = \hbar k. $$ {#eq:ope-p-of-k}
So the momentum sits in the turning of the hands. What reads it out? The derivative tells how a function changes from place to place. For our wave
$$ \frac{\mathrm{d}}{\mathrm{d}x}\,\mathrm{e}^{\mathrm{i}kx} = \mathrm{i}k\,\mathrm{e}^{\mathrm{i}kx}. $$
Look: what comes out is the function that went in, times a number. The wave that travels is an eigenfunction of the derivative. The number is $\mathrm{i}k$, and we would like to have $\hbar k$. So multiply by $-\mathrm{i}\hbar$, since $-\mathrm{i}\times\mathrm{i} = 1$.

::: law law:ope-momentum (The operator of the momentum) {evidence=xp:orb-nickel lean="none: an assignment that experiments support"}
The momentum along $x$ belongs to the operator
$$ \hat p = -\mathrm{i}\hbar\,\frac{\mathrm{d}}{\mathrm{d}x}. $$ {#eq:ope-momentum}
Its eigenfunctions are the waves $\mathrm{e}^{\mathrm{i}kx}$, and their eigenvalues are $\hbar k$.
:::

What did we put in? Only $p = h/\lambda$, the relation that Davisson and Germer tested with a crystal of nickel (@xp:orb-nickel in P1). The rest was writing.

Does it agree with what we have? The energy of motion is $p^2/2m$. Let $\hat p$ act twice: $(-\mathrm{i}\hbar)^2 = -\hbar^2$, so $\hat p^2 = -\hbar^2\,\mathrm{d}^2/\mathrm{d}x^2$. Divide by $2m_\mathrm{e}$, and there is $\hat T$ of @eq:ope-hamiltonian. The minus sign that looked so odd in Chapter 2 is the square of an i.

::: example ex:ope-one-electronvolt (An electron of 1 eV)
From $E = \hbar^2k^2/2m_\mathrm{e}$ with 0.0381 eV nm² we get
$$ k = \sqrt{\frac{1}{\qty{0.0381}{}}} = \qty{5.12}{}\ \text{per nm}. $$
The wavelength is $2\pi/5.123 = 1.226$ nm. The momentum is $\hbar k = 5.40\times10^{-25}$ kg m/s. Divided by the mass this is $5.93\times10^5$ m/s, or 593 km in each second. With 3 eV the wave number is $\sqrt3$ times as large, 8.87 per nm, and the wave has 0.708 nm.
:::

::: example ex:ope-test-a-function (Which of these has a sharp momentum?)
Send four functions through $-\mathrm{i}\hbar\,\mathrm{d}/\mathrm{d}x$ and divide.

- $\mathrm{e}^{-\mathrm{i}kx}$ gives $-\hbar k$ times itself. Yes: this electron flies to the left.
- $\cos kx + \mathrm{i}\sin kx$ is the wave of @eq:ope-running in other clothes. Yes, with $+\hbar k$.
- $\sin kx$ gives a cosine. The shape changes. No.
- $\mathrm{e}^{-x^2/s^2}$, a bell, gives $x$ times the bell. No.
:::

## Both ways at once {#sec:ope-both-ways}

So a sine has no sharp momentum. What does it have? Write it with two hands that turn against each other:
$$ \sin kx = \frac{1}{2\mathrm{i}}\left(\mathrm{e}^{\mathrm{i}kx} - \mathrm{e}^{-\mathrm{i}kx}\right). $$ {#eq:ope-sine-two-ways}

There are both directions in it, in equal parts. Measure the momentum of such an electron, and you find $+\hbar k$ or $-\hbar k$, each in half of the cases. On average the momentum is zero (@fig:ope-real-wave-stands). It is the story of level 2 again: the average is a value that no single electron shows.

::: figure fig:ope-real-wave-stands {fig=q1-03-real-wave-stands width=0.95}
A sine is one wave to the right and one to the left, added. Its square has hills. A single wave has a flat square.
:::

This holds for each real function: its average momentum is zero (@exr:ope-real-momentum-zero). So all levels of a box, all orbitals of P1 that you can draw with plus and minus, belong to electrons that go nowhere on average. They are not at rest. They have an energy of motion, and it is the same for both directions.

Now you also know what the pair on the ring was. In Chapter 2 you could draw $j = +2$ and $j = -2$ as a sine and a cosine, or as two waves that run round to the right and to the left. The second pair is $\mathrm{e}^{\pm\mathrm{i}kx}$. The momentum tells the two apart, and the energy does not.

## The hand turns in time {#sec:ope-time}

A row of hands at one moment is a picture. When does it run? It runs when all hands turn with time. For a photon the energy fixes the frequency, $E = h\nu$ (@eq:lin-photon in P1). Louis de Broglie took the same rule for the electron. So the hand of an electron with the energy $E$ turns $E/h$ times in a second. For 1 eV that is $2.42\times10^{14}$ times, and one turn takes 4.14 fs.

A hand that turns clockwise with time and against the clock along $x$ is
$$ \Psi = \mathrm{e}^{\mathrm{i}(kx - \omega t)}, \qquad E = \hbar\omega. $$ {#eq:ope-running-in-time}
The capital $\Psi$ says that time is in the function. Wait a moment, and the hand that stood at one place is found a little farther to the right. The wave runs to the right.

Again we ask what reads the energy out. The derivative with respect to time gives $-\mathrm{i}\omega$ times the function. So $\mathrm{i}\hbar$ times this derivative gives $\hbar\omega = E$. But $\hat H$ gives $E$, too. Put the two side by side, and there is the law that says how each state goes on.

::: law law:ope-time (How a state changes) {evidence=xp:ope-krypton lean="none: a law of nature, not a theorem"}
As long as nobody measures, the state of an electron changes with time by
$$ \mathrm{i}\hbar\,\frac{\partial\Psi}{\partial t} = \hat H\Psi. $$ {#eq:ope-time}
:::

This is the *Schrödinger equation with time*. We did not derive it. We saw that it fits a free wave, and Schrödinger's bet was that it holds for each $\hat H$. The next section shows a test in which electrons of an atom keep to its timetable.

## Standing still with a turning hand {#sec:ope-stands-still}

Put a level of the box into this law, a function with $\hat H\psi = E\psi$. The answer is quickly found:
$$ \Psi(x, t) = \psi(x)\,\mathrm{e}^{-\mathrm{i}Et/\hbar}. $$ {#eq:ope-stationary}

All places have one common hand, and it turns with the same speed everywhere. What does the cloud do? The square of the length of a hand does not know its direction. So $\lvert\Psi\rvert^2 = \psi^2$ at all times. Nothing moves (@fig:ope-sharp-energy-stands-still).

::: figure fig:ope-sharp-energy-stands-still {fig=q1-03-sharp-energy-stands-still width=0.95}
Level 2 of a box at four moments. The hand has turned, the function has changed its parts, and the cloud is the same.
:::

A state of sharp energy is therefore called a **stationary state**. No average changes in it, and no chance does. An atom in its lowest state can wait for a million years, and its cloud is the same as on the first day. Do not think of the hand as something that goes round *in the box*. It is the angle of a complex number and has no place.

::: example ex:ope-two-clocks (The clocks of two levels)
In a box of 1 nm level 1 has 0.376 eV. One turn of its hand takes
$$ \frac{\const[6]{h}}{\qty{0.376}{eV}} = \qty{11.0}{fs}. $$
Level 2 has four times the energy, 1.504 eV, and its hand needs 2.75 fs. While the first hand turns once, the second one turns four times.
:::

::: remark
**Which zero?** Someone who counts the energy from another floor gets other speeds for the hands. If all energies are higher by 1 eV, each hand turns once more in 4.14 fs. But all of them do so together. No cloud changes, and nobody can measure the speed of a single hand. What can be measured is how much faster one hand is than another. That is the subject of the next section.
:::

We can now collect our operators.

::: figure fig:ope-table-of-operators {fig=q1-03-table-of-operators width=1}
The operators of this volume for one electron on a line. In three directions there is one of the first two for each direction, and $\hat T$ is the sum of three.
:::

::: check chk:ope-travel
1. @fig:ope-check-clock shows the hands of three levels of one box at the start and half a femtosecond later. Which hand belongs to the highest level?
2. A wave is $\mathrm{e}^{-\mathrm{i}kx}$ with $k = 10$ per nm. Which way does the electron fly, and what is its energy of motion?
3. What is the average momentum of an electron in level 3 of a box? What do you find when you measure it once?
4. A friend says: "In a stationary state the electron does not move." Which part of this is right?
:::

::: figure fig:ope-check-clock {fig=q1-03-check-clock width=0.85}
For the first question. Three hands at the start, and the same hands half a femtosecond later.
:::
