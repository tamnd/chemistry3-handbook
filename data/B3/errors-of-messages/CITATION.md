# Citation

Charles C. Traverse and Howard Ochman, "Conserved rates and patterns of transcription errors across bacterial growth states and lifestyles", *Proceedings of the National Academy of Sciences* 2016, 113, 3311 to 3316. doi:[10.1073/pnas.1525329113](https://doi.org/10.1073/pnas.1525329113). The book reference is `traverse2016`. Read in parts on the site of PubMed Central on 2026-12-28.

## Files

- `extract/rates.csv`: two rows. Wrong letters for a million letters of messages, with the uncertainty that the authors give, in *Escherichia coli* and in *Buchnera aphidicola*.
- `fetch.py` checks the table and computes the shares of whole messages.

## Uncertainty

- For *Buchnera* the results have 26.9 for a million, and the abstract has 23. We took the number of the results. The paper was corrected later in the same volume, page E4257; we have not compared the two versions.
- The method counts every letter that differs from the DNA. A letter that was damaged after it was made counts too. So the machine itself may be a little better.
- The authors find no sure difference between the bacteria.
- That the errors fall by chance and each for itself is our assumption.
