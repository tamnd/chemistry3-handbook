---
title: The face between
---

So far we said that the partners are "joined", and we did not look closer. Now we do. In a boat the threads of glass end somewhere inside the resin. Nobody holds them at their ends. *How does a pull get into a thread that nobody pulls?*

## Through the side {#sec:ply-through-the-side}

::: figure fig:ply-side {fig=m3-12-load-through-the-side width=1}
A thread in resin that is pulled from left to right. The resin stretches more than the thread and drags at its side. Below is the stress in the thread from one end to the other.
:::

It gets in through the side. The resin wants to stretch, the thread hardly does, so the resin drags along the skin of the thread. This drag is a shear stress (@def:vsc-shear-stress). We write $\tau$ for the largest one that the face can bear. Right at the end of the thread nothing has been handed over yet, and its stress is zero. With each step inwards a little more force has come in. In the middle it is largest.

You do the same with a rope in your fist. One finger does not hold it. The longer the piece in your hand, the more force you bring in.

How long must the piece be? Long enough to load the thread up to its strength.

::: definition def:ply-critical-length (Critical length) {lean="none: a definition from a model with a constant shear stress"}
The **critical length of a fibre**, $\ell_\mathrm{c}$, is the shortest length at which the stress in its middle can reach its strength. A shorter fibre is pulled out of the matrix. A longer one can be broken.
:::

::: derivation der:ply-critical (One balance of forces)
Take half of a fibre with the diameter $d$, from its end to its middle. Its skin has the area $\pi d \cdot \ell/2$, and the face can hand over the force $\tau \pi d \ell/2$. In the middle the fibre needs $\sigma_\mathrm{f} \cdot \pi d^2/4$ to break. Set both equal:
$$ \ell_\mathrm{c} = \frac{\sigma_\mathrm{f}\, d}{2\tau} . $$ {#eq:ply-critical}
We took $\tau$ as constant along the whole skin. For a face that slips this is a good picture, and for one that holds elastically it is a rough one.
:::

*Read it.* A strong thread needs more length, because there is more to fill in. A thick one needs more, too, because its area grows faster than its skin. A better face shortens it.

::: figure fig:ply-short {fig=m3-12-too-short-to-break width=1}
The stress in three fibres of one kind, with a quarter, once and four times the critical length. A model with a constant shear stress at the face.
:::

::: example ex:ply-critical (A thread that was broken until it would not break)
*The question.* Rodricks and colleagues laid one glass fibre, 16.8 µm thick, into a resin and pulled the resin. The fibre broke again and again, into shorter and shorter pieces, until no more breaks came. The mean length of the last pieces was 0.40 mm. How good was the face?

*The critical length.* A piece a little longer than $\ell_\mathrm{c}$ still breaks once more, into two halves. So the last pieces have all lengths between $\ell_\mathrm{c}/2$ and $\ell_\mathrm{c}$, and the mean is $\tfrac34\ell_\mathrm{c}$. This gives $\ell_\mathrm{c} = 0.40/0.75 = \qty{0.53}{mm}$. The paper says 0.54 [@rodricks2022].

*The face.* A piece of this length has the strength 3,179 MPa. Turn @eq:ply-critical round:
$$ \tau = \frac{\sigma_\mathrm{f} d}{2\ell_\mathrm{c}} = \frac{3179 \times \qty{0.0168}{}}{2 \times \qty{0.53}{}} = \qty{50}{MPa} . $$

*Look back.* The paper gives 51 ± 8 MPa. Nobody can lay a gauge on the skin of such a thread. The fibre did the measuring by itself, by breaking. And look at the length: 0.53 mm is thirty times the thickness. A thread of a millimetre already does a good part of its job. *That is why one can chop threads and stir them into a plastic.*
:::

A long thread wastes only its two ends. The mean stress in a fibre with the length $\ell$ is the full one times $1 - \ell_\mathrm{c}/(2\ell)$, for each end loses a triangle. At ten times the critical length 95 percent are left.

## A liquid that must want to {#sec:ply-wet}

The resin comes as a liquid and gets solid later. In between it has to creep into every gap between the threads. In a paddle there are a million of them.

::: figure fig:ply-bubble {fig=m3-12-resin-that-does-not-wet width=1}
Threads in a cut, twice. On the left the resin wets the threads and fills the narrow gaps. On the right it does not, and air stays where two threads touch.
:::

You know the question from a pan: does the drop spread, or does it stand (@def:pan-contact-angle)? With a small contact angle the resin pulls itself into the gaps, as water does in a towel. With a large one it stays outside. Then a bubble remains just where the threads are closest. A bubble hands over no load. For a crack it is even an invitation, because it is there already.

## A hand with two sides {#sec:ply-fingers}

Glass and resin are not friends by nature. The surface of glass carries groups of oxygen and hydrogen, and water loves it. The resin is a tangle of carbon chains. If water creeps between the two, it takes the place of the resin, molecule by molecule.

::: figure fig:ply-fingers {fig=m3-12-fingers-between-strangers width=1}
The face between glass and resin, once bare and once with a coat of molecules that have two different ends. A sketch and not to scale: each molecule is drawn as a string with two heads.
:::

So people put a third thing between them, a coat that is about as thin as its molecules are long. Each of these molecules has two different ends. The head binds to the oxygen on the glass, and the tail joins the chains of the resin [@tabrizian2023]. It works as an interpreter who speaks both languages. The bundles of threads for boats get such a coat before the resin comes. Without a bond they can slip in it [@wikipediafiberglass2026].

*How much does it weigh?* Nearly nothing. A coat of 1 nm, a size that we choose, on a thread of 16.8 µm is one part in four thousand of its volume. And it decides about $\tau$, and so about the critical length, and so about how much of the glass does its job. We will meet more such small things that decide.

Is a strong face then always the best one? It sounds so. The next section says no.

::: figure fig:ply-check-face {fig=m3-12-check-pulled-or-broken width=1}
Two broken faces, seen from the side. In both the same threads were in the same resin.
:::

::: check chk:ply-the-face-between
1. In one of the pictures of @fig:ply-check-face the face between thread and resin was good, and in the other one it was poor. Which is which? What do the holes tell you?
2. A thread is made twice as thick, and all else stays. What happens to its critical length? Why do the makers of threads like them thin, for two reasons?
3. The two ends of a thread carry no load. Why does it still help to chop threads to 5 mm and not to 0.5 mm, if the critical length is 0.53 mm?
:::
