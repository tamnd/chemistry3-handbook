---
title: Inside the Box
---

Two laboratories measure the same bottle of water. They want to know how much blue dye is in it, and each of them has an instrument that sends light through the bottle and prints how dark it is. The first screen says 0.2134. The second screen says 0.2. The first machine cost forty times as much as the second (@fig:ins-opening).

::: figure fig:ins-opening {fig=a3-01-opening-two-screens width=1}
One bottle and two machines. The bottle, the machines and their numbers are a model, invented for this chapter.
:::

*Which number knows more about the dye?* Most people point at the first one, because it has four digits. Before you do so, ask each machine one more question. What would it say if the bottle held nothing but water?

Neither laboratory has asked. So far we have two numbers and no answer, and you will have the answer at the end of @sec:if-it-were-not-there. On the way you open the box. A number on a screen looks like a property of the water, as if somebody had read it off the bottle. In fact it is made, in steps, one after the other. Light becomes a current, the current becomes a voltage, and the voltage becomes a row of digits. Each step can lose a part of the message, can add something of its own, and can bend it. When you know the steps, you know what the digits are worth.

You carry a good example in your pocket. Suppose that one half of a sheet of paper gets twice as much light as the other half. A phone takes a picture of it, and a program reads the picture. The bright half has the number 255 and the dark half has 188. Twice the light, and not twice the number! Something in the box has bent it, and it did this on purpose.

::: figure fig:ins-three-views {fig=a3-01-three-views-reading width=1}
One reading in three views. What you see: a cup with a blue drink in front of a lamp. What happens inside: molecules of the dye take some of the photons, and the others go on. What one writes: a number, with no trace of the way it came.
:::

## Goals

After this chapter you can:

- cut any instrument into five boxes, and say which box a fault sits in;
- compute the current that a stream of light gives in a detector;
- say when a converter is too coarse for a signal, and what to do about it;
- turn a value in a picture into a share of light;
- find the straight part and the top of a scale in a record;
- say what an instrument would show without the substance, and what a good blank has to contain.

## Are you ready?

1. A photon of green light has a wavelength of \qty{500}{nm}. Which has more energy, this photon or one with \qty{700}{nm}?
2. A cup lets through one tenth of the light. What is its absorbance?
3. What is in a blank, and what is not in it?
4. A current of one ampere flows for one second. How much charge has gone by?
5. A calibration line has the slope 0.040 for each mg/L. What does the slope tell you?

In question 1 it is the one with \qty{500}{nm}: the energy of a photon is $hc/\lambda$ (@law:lin-photon). In question 2 it is 1.00, because $A = -\log_{10} 0.1$ (@def:bee-transmittance). In question 3 everything is in it that the sample has, except the substance you look for (@def:tru-blank). In question 4 it is one coulomb, by the definition of the ampere. In question 5 it tells by how much the reading grows when the concentration grows by \qty{1}{mg/L} (@sec:cal-five-and-blank). If question 2 was hard, read @sec:bee-blank again before you go to @sec:if-it-were-not-there.

## Predict

In the file of a picture one patch has the value 200 and another patch has 100. The two patches got light from the same window. How much more light came from the first patch? Exactly twice as much, less than twice as much, or more than four times as much? Write down your guess. @sec:is-twice-as-much-twice-the-number has the answer.
