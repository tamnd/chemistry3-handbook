---
title: They Lend
---

The first answer looks for what makes the top *bad*. Turn the question round. Could there be something that makes the gap *good*?

It sounds like a play on words. If A lies above B, then B lies below A, and what is the difference? But look for the *cause*, and it is not the same. In the first answer something pushes when the bonds meet. In the second one something holds when they do not.

## A full place and an empty one {#sec:eth-empty}

Every bond has a shadow. When two orbitals add up to the bonding σ, a second one comes with it, the antibonding σ*. In ethane nobody lives there. All seven σ* orbitals are empty, high above the full ones. You could take them for mere mathematics.

But an empty orbital is a place, and electrons go where they find a lower energy. If a full orbital and an empty one overlap, the full one can spread a little into the empty one. You met this in the carbocation, and it has a name, hyperconjugation (@def:hil-hyperconjugation). There the empty place was a p orbital, wide open and low. Here it is only the σ* of a neighbour. The loan is smaller. But it is there.

::: figure fig:eth-sigma {fig=o3-03-sigma-and-sigma-star width=1}
The full σ of one C−H bond, and the empty σ* of a C−H bond at the other carbon atom. The large part of σ* does not lie between the atoms. It points away, behind the carbon atom. The clouds are drawn as a model.
:::

Look closely at @fig:eth-sigma, for the whole answer hangs on one detail. *Where* is the empty place? The σ has its cloud between carbon and hydrogen. The σ* has a node there, a wall where nothing is. A good part of it sticks out on the back of the carbon atom, on the side away from its hydrogen. So a neighbour that wants to lend should come from behind.

And what does "a loan" do to the energy?

::: figure fig:eth-levels {fig=o3-03-two-level-loan width=1}
Two levels before and after they meet. The full one sinks a little, the empty one rises a little. Only the full one has electrons, so the sum goes down. The heights are a model.
:::

The full level sinks in @fig:eth-levels, and that is a gain. Three things make the gain larger: more overlap, a full level that lies high, and an empty level that lies low. If the distance between the levels is twice as large, a small loan is only half as large.

## Who can lend to whom? {#sec:eth-anti}

Take one C−H bond at the front carbon atom. In the gap form exactly one C−H bond of the back points the opposite way, with an angle of 180° between them. Chemists call this place *anti*. The back side of its σ* lies next to our full bond, along its whole length. They fit like two spoons.

On top there is no such partner. The nearest bond is the one that hides behind ours, and it turns its wrong side to us.

::: figure fig:eth-both {fig=o3-03-lending-in-both-forms width=1}
The same two orbitals in both forms, drawn with the same size. Left, the gap form: the full cloud and the back of the empty one have the same sign, and they overlap along the bond. Right, on top: plus and minus meet, and most of the overlap cancels.
:::

How large is the difference? We can compute it with simple model orbitals. Take a full bond at one end, the empty partner of a bond at the other end, turn, and add up the overlap.

::: figure fig:eth-by-angle {fig=o3-03-lending-by-angle width=1}
The overlap of one full C−H bond with one empty σ* at the other end, against the angle between them. It is computed by a program of this book from model orbitals and the measured shape. In the moving figure you turn the back end.
:::

At 180° the overlap is −0.081 and at 0° it is +0.026. The sign has no meaning, for you may draw each orbital with its signs exchanged. The size counts, and it is three times as large in the anti place. Between them, at about 67°, the overlap goes through zero. There a plus part cancels a minus part exactly, though the orbitals are close together.

::: definition def:eth-stereoelectronic-effect (Stereoelectronic effect) {lean="none: a name for a group of effects"}
If the energy or the speed of a molecule depends on how well a full orbital and an empty one *lie* for each other in space, we call this a **stereoelectronic effect**.
:::

The word looks long, but it has only two halves. *Stereo* is the place in space, and *electronic* is the loan. A loan alone does not earn the name. The angle must have a say in it.

## Six loans {#sec:eth-six}

In the gap form of ethane each of the six C−H bonds has exactly one partner in the anti place. So there are six good pairs.

::: figure fig:eth-six {fig=o3-03-six-loans width=1}
The six pairs of the gap form, seen from the end. In each small drawing the full bond is marked blue and its empty partner orange. Three loans go from the front to the back, and three from the back to the front.
:::

Frank Weinhold is one of the friends of this picture. He has put numbers on it with a program that takes a computed molecule and cuts it into bonds and loans. By his cutting one loan in the anti place is worth 10.7 kJ/mol, and one between bonds that hide each other 4.1 [@weinhold2023].

Six loans of 10.7 make 64 kJ/mol. On top six loans of 4.1 make 25. The gap form gains 39 kJ/mol more!

Wait. The whole hill has only 12.5 kJ/mol. The loan explains *three times too much*. Is the picture wrong? No, but it is not the whole bill. Something else must cost about 27 kJ/mol in the gap form, or be missing in our sum. One such thing you can find yourself. Each bond has not one partner at the other end but three. On top the two others stand at 120°, and @fig:eth-by-angle shows that they lend quite well there. We have counted only the best pair.

So we got a number from this picture, and a warning with it. As soon as you name one part of an energy, you must ask for all the others.

Weinhold did another test, and it is a strong one. He told the program to compute ethane *without any loan*, on top and in the gap. Then only 0.4 kJ/mol of the hill were left, or less [@weinhold2023]. Take the loans away, and the reason to stand in the gap is gone.

::: remark rem:eth-fair-loan (Say it so that its friends nod)
The serious form of the second answer is this. *Each full bond can spread into the empty partner of a bond at the other end. It does so best when the two bonds stand anti. Only the gap form has anti pairs, and it has six. So the molecule rests there.* Someone who answers "but nobody lives in σ*" has not touched it. In the real molecule the loan puts a little bit of an electron there.
:::

And the counting rule, one, two, three? In methanol the methyl group turns against a single O−H bond, and the good anti pairs grow in number from methanol to ethane as the hidden pairs do. So the loan agrees with the rule as well as the full clouds do. The list of the hills cannot choose between them.

## Before you go on {#sec:eth-check-three}

::: figure fig:eth-check-pair {fig=o3-03-check-which-pair-lends width=1}
Four pairs of bonds. In each pair the blue bond is full, and we ask for the empty partner of the orange one.
:::

::: check chk:eth-pair
1. In which pair of @fig:eth-check-pair is the loan largest? In which one does the overlap nearly cancel?
2. In pair D the orange bond is a C−F bond instead of a C−H bond. Its σ* lies lower. What does this do to the loan?
3. How many anti pairs of C−H bonds has the form on top?
4. "The loan breaks the orange bond." What is right in this sentence, and what is too much?
:::

Two answers now lie on the table. Both are serious, both have numbers, and both count to three. In the next section we let them meet.
