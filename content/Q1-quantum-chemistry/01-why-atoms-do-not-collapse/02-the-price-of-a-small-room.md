---
title: The price of a small room
---

An electron makes stripes behind two slits, and its wavelength is $h/p$. This is the whole new fact, and P1 has the experiments for it. In this section we ask what the fact costs.

## From a room to an energy {#sec:col-room-to-energy}

Shut a wave into a room. A long wave does not fit into a small room, so the wave must be short. A short wave has a large momentum. A large momentum is a large energy of motion. That is the whole chain, and each link is one line of arithmetic (@fig:col-shrinking-room).

::: figure fig:col-shrinking-room {fig=q1-01-wave-in-a-shrinking-room width=1}
The same half wave in rooms of three sizes. When the room is half as wide, the wave is half as long, the momentum is twice as large, and the energy of motion is four times as large.
:::

How large is the "room" of an electron near a nucleus? There are no walls in an atom. Let the distance be about $r$, on all sides. A wave that goes once round at this distance has the length $2\pi r$, and we take this as the longest one that fits. This is a choice. Section 5 looks at other choices and at what they change.

Then the momentum is $p = h/\lambda = h/(2\pi r)$. The pair $h/(2\pi)$ comes back so often that it has its own sign, $\hbar$, spoken "h bar". So
$$ p \approx \frac{\hbar}{r}. $$ {#eq:col-room-momentum}

::: derivation der:col-room-costs (What a room of the size r costs) {lean="none: an estimate, not a statement with a proof"}
The energy of motion is $\tfrac12 m_\mathrm{e}v^2$, and with $p = m_\mathrm{e}v$ it is $p^2/(2m_\mathrm{e})$. Put @eq:col-room-momentum in:
$$ E_\mathrm{k} \approx \frac{\hbar^2}{2m_\mathrm{e}r^2} = \frac{\qty{38100}{eV.pm^2}}{r^2}. $$ {#eq:col-room-price}
The sign $\approx$ is honest. The size of the room, the $r$, is a rough word, and so is the price.
:::

::: example ex:col-prices (Five rooms and their prices)
What does an electron pay for a room of 1000, 100, 50, 10 and 1 pm?

$38\,100/1000^2 = 0.038$ eV. That is a little more than the $k_\mathrm{B}T$ of a warm room, 0.026 eV, so nobody notices it. The room of 100 pm costs 3.8 eV, which is about as much as a chemical bond. The room of 50 pm costs four times as much, 15 eV. The room of 10 pm costs 381 eV, as much as a soft X-ray photon. And the room of 1 pm costs 38 100 eV.
:::

Ten times smaller, a hundred times dearer. @fig:col-square-law shows this as a straight line, and in @fig:col-squeeze-the-room you can push the walls yourself.

::: figure fig:col-square-law {fig=q1-01-cost-grows-as-the-square width=0.8}
The energy of motion against $1/r^2$. The points are the rooms from 200 to 50 pm. They lie on a straight line through zero.
:::

::: figure fig:col-squeeze-the-room {fig=q1-01-squeeze-the-room width=1 interactive=squeeze-the-room}
Move the walls of the room. The wavelength, the momentum and the energy follow. How small must the room be for 100 eV?
:::

## How do we know? {#sec:col-how-do-we-know}

All of this hangs on $\lambda = h/p$. In 1927 Davisson and Germer sent slow electrons at a crystal of nickel. The rows of atoms in its face act like the lines of a grating. For rows at the distance $d$ the first strong beam has the wavelength $\lambda = d\sin\theta$, with $\theta$ counted from the way back. From the voltage you get the momentum. So each of their readings is a test of the formula, with two independent numbers. @fig:col-evidence has all 16 readings of one of their tables.

::: figure fig:col-evidence {fig=q1-01-diffraction-as-evidence width=0.8}
Sixteen strong beams from the face of a nickel crystal [@davisson1927, Table II]. Across, the wavelength from the voltage by $\lambda = h/p$. Up, the wavelength from the angle. If the formula holds, the points lie on the line.
:::

Fifteen of the sixteen points lie within 3 percent of the line, and one is off by 6 percent. There is no free number in this graph that could have been turned until it fits.

## Nobody pushes {#sec:col-nobody-pushes}

It is easy to hear something wrong in the word "cost". You may see a hand in the small room that pushes the electron out. There is no such hand. The only force in a hydrogen atom is the pull of the nucleus, and it points inward at every place.

Think of a guitar. Slide a finger along the string to make it shorter, and the tone goes up. Did the finger push the tone up? The finger only made the room smaller. The string answers with a higher tone, because a shorter wave swings faster (@fig:col-no-hand).

::: figure fig:col-no-hand {fig=q1-01-no-hand-that-pushes width=1}
A string at three lengths. The tone goes up by the length and not by a push. The electron answers in the same way, with energy in place of a tone.
:::

So we say it like this. A wave that is squeezed into a small room has a large energy of motion. Somebody must pay for it. In a box with walls the walls pay, because you must push them inward. In an atom the pull of the nucleus pays, and it has only so much to give. That is all, and the next section turns it into a number.

## The same thing from the other side {#sec:col-spread-both-ways}

You may miss one thing. A wave with one length goes on for ever, and a wave in a room ends. How can it have *a* wavelength?

It cannot, not exactly. Take a narrow bump and ask which waves you must add to build it. F1 built a square from waves in this way (@sec:wav-square). You need many, long ones and short ones, and they must cancel outside the bump. The narrower the bump, the more lengths you need, and so the more momenta (@fig:col-spread-both-ways). This is the rule of Heisenberg that P1 gave you (@eq:orb-uncertainty). With $\hbar$ it says $\Delta x\cdot\Delta p \ge \hbar/2$.

::: figure fig:col-spread-both-ways {fig=q1-01-spread-both-ways width=1}
Two bumps, and the share of each wave that is needed to build them. The narrow bump needs a broad range of momenta. Computed for bell curves.
:::

Our price list says the same with less care. Where Heisenberg writes "at least $\hbar/(2\Delta x)$", we write "about $\hbar/r$". Chapter 3 makes this exact and proves it.

::: example ex:col-in-the-nucleus (No electron lives in a nucleus)
A nucleus gives off electrons in one kind of radioactivity. Were they in the nucleus before? Let the room be 1 fm, about the size of a proton.

*The momentum.* $p = \hbar/r$. Multiply by $c$ to get an energy: $\hbar c = 197$ MeV fm, so $pc = 197$ MeV.

*The energy.* This is far more than the 0.511 MeV that belong to the mass of an electron. The electron would run at nearly the speed of light, and then $p^2/(2m_\mathrm{e})$ is the wrong formula. The energy is about $pc$ itself, 197 MeV.

*The pull.* One proton at this distance gives $1440/0.001 = 1.44 \times 10^{6}$ eV, or 1.44 MeV. That is less than one part in a hundred of the price.

So an electron cannot live there. It is made at the moment when it leaves.
:::

Notice what the example did. It used the price at a place where the old formula for the energy of motion breaks down, and it said so. In an atom of hydrogen we are far away from this trouble, as Section 4 shows.

::: check chk:the-price-of-a-small-room
1. A room is made three times as wide. What happens to the wavelength, the momentum and the energy?
2. Which room costs 13.6 eV?
3. A muon is 207 times as heavy as an electron. What does it pay for the same room?
4. @fig:col-check-double shows the price of a room for an electron and three other curves. Which one belongs to a room of twice the size, that is, to $2r$ in place of $r$?
:::

::: figure fig:col-check-double {fig=q1-01-check-double-the-room width=0.8}
For the check question 4. The black curve is @eq:col-room-price. Which of the curves A, B and C shows the price of a room of the size $2r$?
:::

You know now what a small room costs. The nucleus pays something for each step inward. Who runs out first?
