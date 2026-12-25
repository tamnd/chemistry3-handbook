---
title: See its shape
---

You have caught it, and you know its name. What does it look like? No microscope with visible light can show it. A protein is 4 nm across, and a wave of light is a hundred times longer. There are three ways around this, and each one sees something else.

## Three ways to look {#sec:wgh-three-ways}

**A crystal and X-rays.** X-rays have waves as short as a bond is long. One molecule bends them far too weakly. In a crystal, billions of equal molecules stand in rank and file, and they all bend the rays in the same directions. From the pattern of spots a computer finds where the electrons are dense, and into this cloud one builds the chain. Lysozyme was the first enzyme that was seen in this way, in 1965 [@wikipedialysozyme2026]. The price is the crystal: many proteins refuse to form one, above all those with loose parts.

**A strong magnet.** NMR leaves the protein in water. It does not take a picture. It measures which hydrogen atoms are near each other, thousands of short distances, and a computer looks for the folds in which all of them are true at once. So one gets not one model but a bundle of them. It works best for small proteins.

**Frozen water and electrons.** One freezes a thin film of the solution so fast that the water has no time to form crystals. The proteins are caught in it, each one lying in another way. An electron microscope takes a hundred thousand grey and grainy pictures, and a computer adds the ones that show the same side. This method, cryo-EM, needs no crystal, and it is at its best with *large* things. Below about 50 thousand g/mol it becomes hard.

A fourth way does not look at all. A computer that has learned from the known structures *predicts* the shape from the sequence. In 2024 half of the Nobel Prize went to the makers of such a program, and there are predictions for nearly all 200 million known proteins [@nobelchemistry2024]. They are often good. But a prediction is not a measurement. When you open a file, look first which of the two it is.

## What "2 Å" means {#sec:wgh-two-angstrom}

Each structure from a crystal comes with a number, its *resolution*, for example 1.8 Å. It says how fine the details are that the measured spots still contain. A *small* number is good. It is no error bar. The place of an atom is known better than that, because one also knows how long bonds are and which angles they make.

::: figure fig:wgh-two-angstrom {fig=b1-13-what-two-angstrom-means width=1}
The same flat ring of six carbon atoms at 1.0, 2.0 and 3.5 Å. At 1 Å each atom has its own hill. At 2 Å you see a ring with a hole. At 3.5 Å there is one flat cloud, and only somebody who knows the sequence knows that a ring is in it. Computed.
:::

Remember this picture when you see a beautiful model at 3.5 Å with all its atoms as sharp little balls. The balls are drawn by the program. They are what the authors have put into the cloud, with good reasons, and not what the rays have shown one by one.

## What a file does not say {#sec:wgh-file-leaves-out}

::: figure fig:wgh-file {fig=b1-13-what-a-file-leaves-out width=1}
Ubiquitin from 1UBQ, a crystal at 1.8 Å. The chain is coloured by how sharply each part was seen. The end with the last four residues is blurred, because it moves.
:::

Take a good file, ubiquitin in 1UBQ [@pdb1ubq], and ask what is *not* in it.

- **The hydrogen atoms.** The file has 602 atoms of the protein. The molecule has 1231. All 629 hydrogen atoms are missing, more than half, because X-rays are bent by electrons and a hydrogen atom has only one. We know where most of them must be, but nobody has seen them here.
- **The movement.** Each atom has a number for its blur. In most of this chain the blur is about 0.4 Å. In the last four residues it is 0.6 to 0.7 Å, and for the last ones the file says that they were seen in this place in only a quarter of the molecules. A loose end waves, and a file shows one moment of the wave, or nothing.
- **The water.** It has 58 water molecules. In the crystal there were many more, but they do not stand still.
- **The life of it.** The file does not say with whom the protein meets in the cell, how long it lives, or what it does. The crystal grew in a tube, and it was measured in the cold or at room temperature, but in no cell.

So a structure is the best picture that we have, and it is a picture. In Chapters 5 to 9 each figure with a file name rests on such a measurement. Now you know what its atoms are worth.

::: check chk:see-its-shape
1. Which file shows finer details, one at 1.5 Å or one at 3.0 Å?
2. In a file a loop of eight residues is missing between residue 40 and residue 49. Did the authors forget it?
3. You want the shape of a protein of 300 thousand g/mol that never forms crystals. Which way do you try first?
4. A page says "structure of protein X", and in small letters "predicted". What may you conclude, and what not?
:::
