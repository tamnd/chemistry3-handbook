---
title: Notes
---

## History

::: note {for=history}
Before there were common forms, a laboratory that changed its instrument could lose its old spectra, though the disks were still there. Robert McDonald and Paul Wilks described JCAMP-DX in 1988 for infrared spectra [@mcdonald1988]. The idea was simple: only characters that every computer knows, names in front of values, and a check at the end of a packed line. Later it was widened to other kinds of spectra. We read parts of their paper, and we took the example with 53 readings and the table of signs from it.

MassBank began in Japan as an open collection of mass spectra, to which many laboratories give their records [@horai2010]. We read only the abstract of the paper. The records of this chapter come from its public folder of files, and each has its licence in the head.
:::

## For teachers

::: note {for=teachers}
No computer is needed. Print the ten lines of @fig:fil-check-odd in large letters and let pairs look for the faults before anybody says the word "file". Then do the packed line on the board, with one learner for each piece.

Four ideas get in the way, and the chapter meets each one: that a file is a table (@sec:fil-light-to-text), that looking changes nothing (@mis:fil-spreadsheet-shows), that an empty field is a zero (@sec:fil-empty), and that the numbers speak for themselves (@mis:fil-file-is-the-data). Only for the second one do we have a count from the literature [@ziemann2016]. For the others we know of no study.

@lab:fil-ten-glasses is not yet tested by a person, and all numbers in it are computed. Try it yourself first, with the phones that your class has. Some phones hold the exposure from one picture to the next, and then the surprise does not come. The best part is the last step, the card. Exchange the cards between groups, and let each group write down its questions.

For a short lesson take @sec:fil-six-questions, @sec:fil-two-points and @sec:fil-raw-stays. They stand without the packed spectrum.
:::

## Where the numbers come from

- *The enzyme runs.* Three files from the data of Frère, Verlaine and Matagne [@frere2023], doi 10.5281/zenodo.10059024, under CC BY 4.0. They lie in `data/F5/frere-raw` as they came, byte for byte. That a program for tables made the second point is our guess. The authors do not say it.
- *The packed spectrum.* The test example in the paper of McDonald and Wilks [@mcdonald1988]. Title, owner and the unit of x in our small file are ours, and so is the line with the lost sign.
- *Caffeine.* Three records of MassBank from Eawag [@eawagcaffeine], under CC BY. The masses of the atoms in @exr:fil-mass-spectrum are those of the lightest isotopes, rounded.
- *The names of genes.* The counts are from Ziemann, Eren and El-Osta [@ziemann2016], whose paper we read.
- *Outputs.* All outputs come from runs of the programs in `examples/F5` with Go 1.26.5 on Linux.
- *The ten glasses.* Computed, with an absorbance of 0.06 for each drop and the rule for pixels in @pit:sol-pixel-is-not-light. For the camera that helps we let the mean of the picture stay the same, with the glass on three quarters of it.
- *Invented.* The cup in the check of the first section, the five solutions with a gap, the lost line, the changed reading 0.0972, the head with "blue 3", the values of the photograph, and all files in the problems but the one of caffeine.

## Where it goes

Chapter 4 draws what this chapter has read. Chapter 5 fits a line through it, and there the enzyme comes back. Chapter 12 asks a public server for records, and its first question will be the one of this chapter: what does the file say about itself?

## Talk about it

1. A program for tables turns names into dates, and it does so to help. Who should change: the program, the people who use it, or the names?
2. Your teacher asks for a clean table without remarks. You have mended three values. What do you hand in?
3. Should every published paper come with its raw files? Think of a reason for it and of one against it.
