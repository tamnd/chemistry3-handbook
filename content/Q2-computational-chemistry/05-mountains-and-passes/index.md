---
title: Mountains and Passes
---

::: figure fig:sad-opening {fig=q2-05-opening-clock-of-ammonia width=1}
A tube with ammonia gas, and inside it molecules that turn inside out like umbrellas in the wind. A radio wave with the same beat goes through the gas.
:::

A molecule of ammonia is a small umbrella. The nitrogen atom is the tip, and the three hydrogen atoms hang below it. In the gas this umbrella turns inside out, again and again, about 24 thousand million times in a second (@sec:nmd-umbrella). Its beat is so even that in 1949 the National Bureau of Standards in Washington used it to run the first atomic clock of the world [@nistatomicclocks2026].

For each turn the nitrogen atom has to get to the other side. On the way there is one moment in which all four atoms lie in one plane. This flat shape costs energy, so it is a mountain that the molecule has to cross, or something like it. **How high is this mountain? And how does a program find a place where no molecule ever rests?**

The second question is the odd one. A program that goes downhill finds valleys, and Chapter 4 was all about that. The flat ammonia is no valley. Put a ball there, and it rolls away to one side or the other. It is the highest place on the way from one valley to the next. Mountain people have a word for such a place. They call it a pass, and they build their roads over it.

::: figure fig:sad-three-views {fig=q2-05-three-views-umbrella width=1}
Ammonia in three views. You see a colourless gas in a tube. The molecules in it turn inside out. And on the page there are two valleys with a pass between them.
:::

Chemists care about passes more than about most valleys. When a molecule turns, flips or reacts, it goes over one. The height of the pass says how often this happens, and its shape says what the atoms do at the narrowest place. No camera can photograph it, because nothing stays there. So here the computer shows us something that is very hard to get in any other way, and we must be all the more careful with what it says.

(Ammonia burns the skin and the eyes and is toxic to breathe [@pubchemammonia2026]. In this chapter it is a set of numbers.)

## Goals

After this chapter you can:

- say what makes a point a pass, and find it in a list that a program prints;
- say why a pass is *not* the highest place around;
- walk to a pass on a small surface, by hand and with a program, and say why some starts fail;
- prove which two valleys a pass joins;
- compute the height of a pass, and say which error the method and the set of functions bring;
- put the shapes of a ring into order by their number of imaginary waves.

## Are you ready?

1. All slopes at a place are zero, and one curvature is below zero. Which way does a ball roll that lies there?
2. Which step does Newton's rule take, and why does it sometimes lead uphill?
3. An optimizer starts with a straight water molecule. Where does it end, and why?
4. A pass becomes higher by a few kilojoules. What happens to the rate?

The answers are these. It rolls along the direction with the bad curvature, to one side or the other, and along no other direction (@fig:min-bowl-ridge-top). The step goes to the flat place of a parabola, and that can be a top (@sec:min-uphill). It ends straight, because no force points to the side (@sec:min-straight-water). The rate falls by a *factor* and not by an amount, about ten for each 5.7 kJ/mol at 25 °C (@law:pas-eyring). If the first answer is new to you, read @sec:min-all-up again before you go on.

## Predict

A walker stands in a valley in thick fog. She wants to get out, so she has made a rule for herself: always go up, but in the direction in which the ground rises most gently. Where does she end?

- A: on a pass, always;
- B: on the top of a mountain;
- C: sometimes on a pass, and sometimes nowhere.

Write down your letter and one reason. In @sec:sad-starts-that-fail a program walks for her, 2475 times.
