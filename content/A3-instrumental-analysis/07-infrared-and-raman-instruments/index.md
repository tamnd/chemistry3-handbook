---
title: Infrared and Raman Instruments
---

::: figure fig:ift-opening {fig=a3-07-opening-one-detector width=1}
All the light of the lamp falls on one detector, and one mirror moves on a rail. A drawing, not to scale.
:::

Tune a guitar. Two strings should give the same note, and they nearly do. Strike both, and the sound is not steady. It swells and fades, swells and fades, about twice in a second. Turn the peg a little. Now the swelling is slower. A bit more, and it takes four seconds from one swell to the next. Then it is gone, and the strings are in tune.

You have just measured the distance between two notes, and you did not know either of them. Your ear got one sound, the sum of both. You did not have to take them apart. You had to *wait*, and the nearer the two notes were, the longer you had to wait.

Now open the lid of a modern infrared spectrometer, in your mind. (The real one stays closed.) You look for the part that sorts the light. In Chapter 1 we cut each instrument into five boxes, and one of them was the selector. For light this is a slit with a grating or a prism, which spreads the colours out side by side. You find a lamp. You find a place for the sample and a detector. But there is no slit, and there is no grating. All the light, of all colours, falls on one detector at the same time. All that moves is a mirror, on a rail, forward and back, a centimetre or so.

And yet out comes a spectrum with thousands of points, after a few seconds.

*How can a colour be found in a sum?*

It is the trick of the guitar, turned round. We shall do it once by hand, with eight numbers and a pencil, so that nothing about it stays hidden. Then we ask what it costs and what it gives. After that there are two more instruments that begin with something that sounds like a mistake. One shines light of the *wrong* colour on a molecule and still finds its vibrations. The other has no light at all. It has a magnet, gives a push, and listens.

## Goals

After this chapter you can:

- read the path difference from the place of the mirror;
- say what one colour, two colours and a whole lamp write on the detector;
- find a wave again in a sum, by hand;
- say how far the mirror has to travel to part two lines;
- compute what it brings to look at all colours at once, and say when it brings nothing;
- say what Raman light is, where its lines stand, and when it is the better choice;
- say how a magnet listens, and why too short a wait spoils a number.

## Are you ready?

You need four things.

*Waves in step.* Two waves that arrive in step make bright light. If one is half a wave late, they put each other out (@sec:wav-beats has the sound).

*Counting waves.* A chemist counts how many waves fit into one centimetre. This is the wavenumber $\tilde\nu$, in $\unit{cm^-1}$. Light of 10 µm has $\qty{1000}{cm^-1}$. Bonds vibrate between about 400 and $\qty{4000}{cm^-1}$ (@sec:ifr-wavenumber).

*The mean of many.* Noise that comes by chance gets smaller with repeats, by the square root of their number (@law:fou-many-scans).

*The transform as a tool.* Chapter 7 of volume F5 finds waves in a record with a program. If you know it, a part of this chapter is an old friend, and you can look at what the *instrument* does with it. If you do not, you need nothing from there.

1. How many waves of 10 µm fit into 1 mm?
2. Light of 5 µm: what is its wavenumber?
3. One wave comes 5 µm later than its twin of the same kind. Both have 10 µm. Bright or dark?
4. You take the mean of 100 scans in place of one. How much smaller is the noise?

The answers are: 100; $\qty{2000}{cm^-1}$; dark; ten times.

## Predict

A gas has two lines, and they are only $\qty{1}{cm^-1}$ apart, say at 2100 and at $\qty{2101}{cm^-1}$. The instrument sends light on two ways and lets one beam run behind the other. How far must it run behind, before you can tell that there are two lines?

- about 0.01 cm
- about 1 cm
- about 1 m

Write your choice down, with one sentence for the reason. The guitar may help. @sec:ift-path-and-detail has the answer.
