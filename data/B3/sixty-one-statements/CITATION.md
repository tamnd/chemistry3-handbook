# Citation

Sixty-one statements of groups, councils and countries on changes in the germ line of people, from the years 2015 to 2018. For each statement the table says how it answers nine questions. B3, Chapter 14, counts the answers and asks what a count can show.

Carolyn Brokowski, "Do CRISPR Germline Ethics Statements Cut It?", *The CRISPR Journal* 1(2), 115 to 125 (2018), doi:[10.1089/crispr.2017.0024](https://doi.org/10.1089/crispr.2017.0024), Table 1. We read the article on 2026-12-28 on the page <https://pmc.ncbi.nlm.nih.gov/articles/PMC6694771/>. The book reference is `brokowski2018`.

## Files

- `extract/statements.csv`: one row for each statement, in the order and with the numbers of the article. The columns are the number, the region, the year, the group and nine questions. In these, `+` means "expressly stated", `-` means "expressly denied" and `0` means "not expressly addressed or ambiguous".
- `fetch.py` checks the counts. With a folder it gets the page of the article and compares its table with ours.
- `SHA256SUMS` has the checksums of these two files and none of the page of the article. The page around the table can change while the table stays the same, so `fetch.py` compares the table.

## What we changed

- The nine headings are shorter, and in our words. In the article they are: distinction between preclinical and clinical research; moratorium (a temporary prohibition of any activity); should be impermissible currently; mechanical and technical concerns; safety concerns; enhancement should be impermissible currently; difficulties with informed consent; public input encouraged; societal consensus encouraged.
- The numbers of the references behind the names of the groups are left out, and also the notes "see report number". The article has two signs for "denied", a hyphen and a minus sign. We write one.

## Uncertainty

- The author sorted the statements herself. Another reader could sort some of them in another way.
- The article says that its choice is not complete. Some groups have two statements in the table, and some statements were written together with others.
- The colours of the pie in the article (54, 11, 30 and 5 percent) split the `+` of the third question into two parts. The table does not show this split.
