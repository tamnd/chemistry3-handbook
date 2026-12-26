---
title: What the meter cannot say
---

A voltmeter needs two wires, and so it can never speak about one electrode. But a voltmeter is not the only instrument in the world.

## Light needs no second wire {#sec:abs-light-needs-no-wire}

You have seen a metal lose electrons without any wire. In Volume P1 light fell on sodium, and electrons flew out (@sec:lin-weak-lamp-wins). Each metal had its price. Below a certain size of the packets no electron came, and above it they came at once.

::: figure fig:abs-light-pulls-an-electron {fig=p7-14-light-pulls-an-electron width=1}
Light of 250 nm meets silver. Each packet brings 4.96 eV. The electron pays 4.26 eV to leave, and at most 0.70 eV is left for its flight. The price is the work function. Drawn as a ladder of energies, not as a place. Value from [@wikipediaworkfunction2026].
:::

::: definition def:abs-work-function (Work function) {lean="none: a definition"}
The [work function]{.idx} $W$ of a metal is the work that takes one electron from the inside of an uncharged piece to rest just outside its face. *Just outside* means many atoms away from the face, so that the metal has let go of the electron, and still near to it when compared with the size of the piece.
:::

So here is a number that belongs to one piece of metal. There is no second electrode, no water and no agreement about hydrogen. Potassium has 2.29 eV, sodium 2.74 eV, mercury 4.475 eV, and platinum more than 5 eV [@wikipediaworkfunction2026; @haridy2026].

::: example ex:abs-fastest-electron (Which light, and how fast?)
Silver in small crystals has $W = \qty{4.26}{eV}$ [@wikipediaworkfunction2026]. Which light can free its electrons?

*The limit.* $1239.84/4.26 = \qty{291}{nm}$. Light with a longer wave frees none, however bright it is.

*Light of 250 nm.* A packet has $1239.84/250 = \qty{4.96}{eV}$. The fastest electrons keep $4.96 - 4.26 = \qty{0.70}{eV}$.

*For a mole.* $4.26\times96.485 = \qty{411}{kJ}$. This is as much as a strong bond costs.
:::

## Three faces of one crystal {#sec:abs-three-faces}

Now something strange. Cut one crystal of silver in three directions. Measure the price at each face. You get 4.52, 4.64 and 4.74 eV [@wikipediaworkfunction2026].

It is one crystal. Inside it, every electron at the top of the filled levels has the same energy, or it would move until it had. So the inside cannot be the reason. The empty space outside is the same, too. What differs must lie in between: in the last layers of the face itself.

A face is never only an end. The atoms there have neighbours on one side only, and their electrons spread a little farther out than the nuclei do. So there is a thin layer with less negative charge inside and more outside. Each electron that leaves must cross it. How thick it is depends on how close the atoms stand in this face. You know such a thing from Chapter 4: two sheets of charge, close together, make a step of the potential.

So even a naked metal has a skin, and the skin has a voltage.

## Inside, outside and the skin {#sec:abs-inside-outside-skin}

This gives us three words. The inner potential $\varphi$ is the one of @def:sit-inner-potential.

::: definition def:abs-outer-potential (Outer potential and surface step) {lean="none: a definition"}
The *outer potential* $\psi$ of a body is the electric potential just outside its face. The *surface step* $\chi$ is the part of the inner potential that comes from the face:
$$ \varphi = \psi + \chi. $$ {#eq:abs-skin}
:::

::: figure fig:abs-inside-outside-skin {fig=p7-14-inside-outside-skin width=1}
The potential on the way from the middle of some water into the empty space above it. It is level in the water, and it is level just outside. The change sits in the skin. Its height is drawn as 0.17 V, the value that @sec:abs-skin-in-or-out finds. The width of the skin is a sketch.
:::

Water has such a skin as well. A molecule in the middle has neighbours all round, and it points this way now and that way next. At the surface half of the neighbours are missing. There the molecules do not point in all directions equally. A small lean of many small dipoles is enough for a step.

::: figure fig:abs-water-turns-at-its-skin {fig=p7-14-water-turns-at-its-skin width=1}
Water below and empty space above. In the skin a little more of the hydrogen points into the water than out of it, and the liquid is then positive against the space outside. The lean is drawn much too strong. A sketch, not a computation.
:::

## What an instrument reaches {#sec:abs-what-an-instrument-reaches}

Which of these can somebody measure? Go through them one by one.

*Two wires of one metal.* The metal is the same at both ends, so only the potential can differ. This is the voltmeter.

*Two places outside.* An electron at rest in empty space has no neighbours and no chemistry. So the difference of two *outer* potentials is a clean question, and there is an instrument for it. You put two plates close together and let one of them swing. If there is a field between them, charge runs to and fro in the wire that joins them. Then you put a voltage into this wire until the charge stands still, and read it. The method carries the name of Kelvin [@wikipediaworkfunction2026]. One of the plates may be the surface of a liquid.

*Inside the metal against inside the water.* Here the way is closed. You can only ask with a charged thing, and a charged thing feels the stuff around it as well as the potential. Chapter 2 showed that no experiment takes these two apart (@sec:sit-two-parts).

*Inside the water against outside.* It is closed for the same reason. An ion that leaves the water loses its neighbours *and* crosses the skin. You measure the sum.

::: figure fig:abs-what-an-instrument-reaches {fig=p7-14-what-an-instrument-reaches width=1}
Four differences. Two of them can be measured, and two cannot. The rule behind it: at both ends the test particle must have the same surroundings.
:::

::: derivation der:abs-two-metals (Two metals that touch) {lean="none: one subtraction, from the law of equal values at rest"}
*The question.* Two metals with the work functions $W_1$ and $W_2$ are joined by a wire. What is the difference of the potentials just outside of them?

*Inside.* Electrons can cross, so $\tilde\mu_\mathrm{e}$ is the same in both (@law:sit-equal-at-rest). Count it for one electron.

*Outside.* An electron at rest at the potential $\psi$ has the energy $-e\psi$. By @def:abs-work-function it lies $W$ above the electrons inside:
$$ -e\psi_1 = \tilde\mu_\mathrm{e} + W_1, \qquad -e\psi_2 = \tilde\mu_\mathrm{e} + W_2. $$

*Subtract.*
$$ \psi_1 - \psi_2 = \frac{W_2 - W_1}{e}. $$ {#eq:abs-two-metals}
The metal that holds its electrons more tightly has the lower potential outside. It took some electrons from the other one.
:::

Put the faces of the silver crystal into @eq:abs-two-metals. Outside the face with 4.52 eV the potential is 0.22 V higher than outside the face with 4.74 eV. So a single piece of silver, at rest and with no net charge, has an electric field around it. Its two faces are like the poles of a tiny battery. But no current ever comes from it, because inside all electrons are level.

::: figure fig:abs-check-which-difference {fig=p7-14-check-which-difference width=1}
For question 1. Two metals stand in one water and are not joined. The letters mark places inside the metals, inside the water, just outside of each of the three, and in two copper wires.
:::

::: check chk:what-the-meter-cannot-say
1. In @fig:abs-check-which-difference: which of these can be measured: the potential of P against Q, of A against B, of A against W, of D against E, of W against S?
2. You polish a metal and a film of oil stays on it. Can this change its work function? Can it change the energy of the electrons deep inside?
3. Aluminium has 4.06 eV and mercury 4.475 eV. They are joined by a wire. Which one has the higher potential just outside, and by how much?
4. Someone says: "The work function is measured without a second electrode, so it has no second end." What is the second end?
:::
