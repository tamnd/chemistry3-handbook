---
title: PCR
---

Somewhere in a glass there is *one* molecule with the text that you look for. Around it are a thousand million that you do not want, and they are made of the same four letters. You cannot see it, and you cannot pick it out. *How do you make it shout?*

::: figure fig:pcr-opening {fig=b3-12-opening-one-in-a-haystack width=1}
One thread with the right text among threads that look the same.
:::

You could try to throw the others away. This is the way of the chemist who cleans a sample, and with one molecule it is hopeless. The method of this chapter goes the other way. It does not take anything out. It copies the one text, then copies the copies, and after thirty rounds there are 1,073,741,824 of them. For a text of 300 pairs this is a third of a nanogram. It is little, and yet enough for a dye to glow.

The method has three letters, PCR, and by now many people have heard them. Few can say what happens in the glass. The usual answer is "it copies the DNA". That is half true, and the wrong half is the interesting one: *who tells the enzyme where to stop?*

::: figure fig:pcr-three-views {fig=b3-12-three-views-pcr width=1}
PCR in three views. For the eye a small tube begins to glow. For the molecule two short strands sit down on two long ones, and an enzyme writes on from their ends. On paper there is a curve that stays flat, climbs and gets flat again.
:::

This chapter is about the idea, and not about the work at the bench. You will find no amounts, no times and no program for a machine in it. The only text that we copy is the gene of insulin.

## Goals

After this chapter you can:

- say what the heat, the two primers and the polymerase do, and what is used up;
- follow every strand through four rounds and say when the first copy with two clean ends appears;
- say why a primer of twenty letters finds one place in a genome;
- compute with a yield below one, and turn a difference of cycles into a ratio with its error;
- name four things that the test does not say.

## Are you ready?

1. A strand says 5′-AGCCTT-3′. A polymerase can only add letters at a 3′ end. Which way does the new strand grow, to the right or to the left?
2. The salt around a double strand is made ten times thinner. Does the strand melt sooner or later?
3. How many different words of six letters can you write with A, C, G and T?
4. A dye glows only while it sits in a double strand. What does its light count?

The answers are these. In question 1 it grows to the right, because the 3′ end is on the right (@sec:dna-opposite). In question 2 it melts at a lower temperature, for then fewer ions of the salt stand around the two strands, and their charges push each other harder (@sec:dna-salt). In question 3 there are $4^6 = 4096$. In question 4 it counts pairs in double strands, whatever their text says. (What glowing means is in @def:lau-fluorescence.)

You also need the melting temperature of a short piece (@sec:dna-melt).

## Predict

Two glasses run side by side with the same mixture. Both begin to glow, and one of them reaches the same brightness *three cycles before* the other. How many times more of the text did it have at the beginning: 3, 6, 8 or 1000 times?

Write down your guess and one reason. The answer is in @sec:pcr-cycles-into-a-ratio, and it has a small surprise.
