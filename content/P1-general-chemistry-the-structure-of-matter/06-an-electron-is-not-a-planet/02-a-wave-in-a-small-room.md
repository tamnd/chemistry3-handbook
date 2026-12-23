---
title: A wave in a small room
---

A wave on the open sea can have any length. Tie it down at two ends, and it loses this freedom. You can hear this on a guitar.

## Only some waves fit {#sec:orb-only-some-waves-fit}

Pluck a string in the middle and look closely. The two ends cannot move, for they are tied. Between them the string swings as one belly, and you hear its deepest tone. Now touch the middle with a finger while the string sounds. The belly breaks into two halves, one goes up while the other goes down, and the tone jumps higher. @fig:orb-string-modes shows what a string of the length $L$ can do.

::: figure fig:orb-string-modes {fig=p1-06-string-modes width=0.85}
The string at its two outer places, and in between. It can swing with one half wave, with two or with three. A wave that arrives at the wall in full swing cannot stay.
:::

There must be a whole number of half waves between the walls. We call this number $j$. So the wavelength is $2L$, or half of this, or a third of this, and nothing in between:
$$ \lambda = \frac{2L}{j}, \qquad j = 1, 2, 3, \ldots $$ {#eq:orb-half-waves}

No law was needed for this, only two tied ends. And yet whole numbers came out. This is what de Broglie had in mind. The ladder of levels in Chapter 5 has whole numbers in it, and nobody could say where they come from. A wave with tied ends has them for free.

So put an electron into a room with two hard walls, where it cannot get out. Its wave must be zero at both walls. Each wave that fits has a wavelength, and a wavelength is a speed. A speed is an energy. Let us go down this chain once. From @eq:orb-de-broglie and @eq:orb-half-waves we get $m_\mathrm{e}v = h/\lambda = jh/(2L)$. The energy of motion is $\tfrac{1}{2}m_\mathrm{e}v^2$, which is the same as $(m_\mathrm{e}v)^2/(2m_\mathrm{e})$.

::: model mod:orb-box (An electron in a room) {lean="none: a model with hard walls, not a statement to prove"}
- The electron can move along a line of the length $L$, between two walls that it cannot pass.
- Between the walls nothing pulls at it.
- Its wave has $j$ half waves in the room, with $j = 1, 2, 3, \ldots$

Then its energy is
$$ E_j = \frac{j^2 h^2}{8 m_\mathrm{e} L^2}. $$ {#eq:orb-box}
:::

::: example ex:orb-one-nanometre (A room of one nanometre)
One nanometre is about as long as a chain of eight carbon atoms. The lowest energy there is
$$ E_1 = \frac{\const[6]{h}^2}{8 \times \const[6]{m_e} \times (\qty{1.00}{nm})^2} = \qty{0.376}{eV}. $$
With two half waves the energy is four times as large, 1.50 eV. The jump from the first level to the second costs 1.13 eV. The rule of @sec:lin-one-straight-line turns this into light: $1240/1.13 = 1100$ nm. This is infrared.
:::

@fig:orb-box-levels draws each wave on its level. More half waves mean a shorter wave, and a shorter wave means more energy. The numbers run as 1, 4, 9, 16. So the steps of this ladder get *longer* on the way up. In the hydrogen atom they get shorter. The room there is no box with hard walls, and it gets wider the higher the electron stands. But the reason for the steps is the same.

::: figure fig:orb-box-levels {fig=p1-06-box-levels width=0.85}
A room of 1 nm. Each wave is drawn on the line of its level. No level lies at zero.
:::

## A smaller room costs more {#sec:orb-smaller-room}

Look at where $L$ stands in @eq:orb-box. It is below the line, and it is squared. Make the room half as long, and every level goes up to four times its height. In @fig:orb-smaller-room-costs-more you can push the walls together yourself.

::: figure fig:orb-smaller-room-costs-more {fig=p1-06-smaller-room-costs-more width=0.85 interactive=smaller-room-costs-more}
Three rooms on one scale of energy. The arrow is the jump from the first level to the second. The light for it has 4400 nm, 1100 nm and 270 nm.
:::

Nature has rooms of this kind, and you may have worn one. Many dyes hold a chain of carbon atoms on which some of the electrons can run from end to end. In 1949 Hans Kuhn treated such a chain as a box. @fig:orb-dye-colour-from-a-box does it for four dyes that differ only in the length of the chain [@lakehead2013, Table 7.1].

Two electrons go into each level, for a reason that comes in @sec:orb-two-in-one. With 6 electrons the levels 1, 2 and 3 are full. The smallest jump goes from level 3 to level 4, and the dye takes up the light for this jump. Each longer chain brings two more electrons and two more bonds. The room grows, and the levels come closer together.

::: figure fig:orb-dye-colour-from-a-box {fig=p1-06-dye-colour-from-a-box width=1}
Each chain of carbon atoms runs from one nitrogen atom to another. The rings at its ends are left out. The room is the chain and one bond more at each end, with 139 pm for each bond. Open circles: the light for the smallest jump, computed. Full dots: the light that the dye takes up most, measured, in its own colour. The last dot is at the edge of what an eye can see.
:::

How good is this? The box says that the first dye has no colour, since 328 nm is ultraviolet. In truth it takes up violet light. All four computed waves are too short, by 52 to 104 nm. But the order is right, and so is the size of a step, about 100 nm for each longer chain. For a model that knows nothing about the dye except its length, this is a good result. The walls of a real molecule are soft, and the electrons push each other. The model leaves both out.

## Why the electron does not fall in {#sec:orb-why-no-collapse}

Now you can pay a debt that is two chapters old. The nucleus pulls the electron. What keeps it from falling in?

Suppose it did. An electron that sits near the nucleus sits in a small room, and a small room costs energy. Let us see which side wins. The pull has the energy of @mod:lin-bohr, and it is negative. At the distance $r$ it is $-1440/r$ eV, with $r$ in picometres. For the cost we need the length of the wave. Take it as long as one way round the nucleus, $2\pi r$. The same chain as before then gives $38{,}100/r^2$ eV.

<!-- chb:allow U008 27.2 eV is the pull at 53 pm, computed here -->
Go from 106 pm to half of this, 53 pm. The pull gets twice as strong, from $-13.6$ to $-27.2$ eV. The cost gets four times as large, from 3.4 to 13.6 eV. The sum goes down, from $-10.2$ to $-13.6$ eV, so the step pays. Now go on to 20 pm. The pull gives $-72$ eV, and the cost is 95 eV. The sum is above zero. @fig:orb-why-no-collapse has the whole curve.

::: figure fig:orb-why-no-collapse {fig=p1-06-why-no-collapse width=0.85}
Far out the pull rules, close in the cost of the small room. The sum has its lowest point at 53 pm, with $-13.6$ eV.
:::

There is a lowest point. *The electron does not fall in, because the small room near the nucleus would cost more than the pull can pay.* No wall is needed for this, and no running in circles. This is why an atom has a size at all.

::: remark
**How much of this is luck?** The lowest point lies at the radius $a_0$ of Bohr's first circle, and its energy is that of the hydrogen atom. This good fit comes from our choice of $2\pi r$. With $4r$ the lowest point would lie at 131 pm and $-5.5$ eV. What does not depend on the choice is the form of the curve. The cost goes with one over $r^2$ and the pull with one over $r$. So close to the nucleus the cost always wins. The full theory is Schrödinger's equation of 1926. It gives $-13.6$ eV without any choice, and volume Q1 solves it.
:::

## It cannot lie still {#sec:orb-cannot-lie-still}

Look once more at the lowest level of the box. It is not at zero. Can the electron not give away this last bit of energy and rest?

No. At rest it would have no speed. By the formula of de Broglie its wave would be endlessly long, and such a wave does not fit into any room. So everything that is locked in must move, even at the lowest temperature. There is a rule behind this, found by Werner Heisenberg in 1927. *The more exactly you fix the place of a thing, the less exactly its speed can be fixed.* Call the spread of the place $\Delta r$ and the spread of the speed $\Delta v$. Then
$$ \Delta r \cdot \Delta v \ge \frac{h}{4\pi m}. $$ {#eq:orb-uncertainty}

::: example ex:orb-room (The place is known to 100 picometres)
An electron belongs to an atom, so you know where it is to about 100 pm. The spread of its speed is at least
$$ \Delta v = \frac{\const[4]{h}}{4\pi \times \const[4]{m_e} \times \qty{100}{pm}} = \qty{5.8e5}{m/s}. $$
This is 580 km in one second. For a ball of 100 g in a room of the same size it is $5\times10^{-24}$ m/s. In the whole age of the universe such a ball would not get as far as the width of a hair.
:::

This is not a complaint about our instruments. Max Born, who worked on the theory with Heisenberg, put it in this way: a grain of sand has at every moment a place and a speed. An electron does not have both [@born1954, pp. 262 to 263]. A path is a list of places with the times when the thing was there, and each point on it has a place and a speed. So an electron in an atom has no path that anyone could draw.

What can we draw, then? The dots.

::: check chk:a-wave-in-a-small-room
1. A string is 60 cm long. Which wavelengths can it have? Give the three longest.
2. You make the room of an electron three times as long. What happens to its lowest energy?
3. Why does no level of the box lie at zero?
4. An electron sits 10 pm from the nucleus of hydrogen. Compute the pull and the cost with the two rules of this section. Which way will the sum drive it?
5. Your friend says: "The electron does not fall in because it is so fast that it always misses the nucleus." What would you ask him?
:::
