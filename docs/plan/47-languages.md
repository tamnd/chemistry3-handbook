# Languages

English is the source text, and each chapter gets its Vietnamese text in a pull request that follows the English one (D19). The system is that of the sister projects. This file gives what is special in chemistry: the names of elements and compounds, which changed in Vietnamese schools with the programme of 2018.

## The order of work

1. A chapter is written in English in `content/<volume>/<chapter>/`.
2. When the English text of the chapter is complete and read, the Vietnamese text is written in `i18n/vi/...` with the same file names. Each file names its English source and its hash.
3. The Vietnamese text is written for a Vietnamese reader, not word for word. The structure is the same: the same blocks, labels, equations, figures and problems in the same order, and `chb check --lang vi` compares them. An example can change its setting where the English one means nothing in Vietnam (a bus fare, a dish, a plant), with the same numbers.
4. A fix that changes the meaning changes both languages in one pull request.
5. A volume whose Vietnamese text is not complete goes out in English, and the release notes say so. It does not stop the release.

A person who teaches or works in chemistry in Vietnamese reads each volume before its first minor release. Until that person is found, the release notes say so.

## Names of elements and compounds

Two styles live side by side in Vietnam. Older books write `natri clorua`, `axit clohiđric`, `rượu etylic`. The programme of 2018 uses the English IUPAC names: `sodium chloride`, `hydrochloric acid`, `ethanol`. It keeps thirteen names of elements in Vietnamese: vàng, bạc, đồng, chì, sắt, nhôm, kẽm, lưu huỳnh, thiếc, nitơ, natri, kali and thuỷ ngân. The compounds of these thirteen take the IUPAC name, so the element is natri and its salt is sodium chloride. A child who learns today uses the new names; their parents know the old ones; the pharmacy and the market use the old ones too.

| Rule | Example |
| --- | --- |
| The text uses the names of the school programme of 2018 | sodium chloride |
| The thirteen elements of the list keep the Vietnamese name, with the English one at first use in each volume | natri (sodium), kali (potassium), sắt (iron) |
| Every other element has its English name, with the older one at first use | magnesium (magie), oxygen (oxi) |
| A compound has its IUPAC name, with the older one at first use, also when its element is on the list | sodium chloride (natri clorua), iron(III) oxide (sắt(III) oxit) |
| A volume for adults (E1, E3, B11) repeats the older name where a label in the market or the pharmacy uses it | acetic acid (axit axetic, in vinegar) |
| `elements.yaml` has `name_en`, `name_vi_element`, `name_vi_compound` and `name_vi_old`; a record in `substances/` has the new and the old name; the search of the site finds all of them | natri, sodium |
| Formulas and symbols are the same in both languages | NaCl |

The source of the list is in 01-research-2026.md. The standards TCVN 5529:2010 and TCVN 5530:2010, to which the programme refers, are read before the glossary is fixed. The spelling follows the programme: hoá học, thuỷ ngân. Where the textbooks differ from the programme, the glossary says which one the books follow.

## The glossary

`i18n/glossary/<shelf>.yaml` fixes one Vietnamese word for each term, with the fields `en`, `vi`, `home`, `source` and `note`. The first version of the tool reads one file for all shelves, `i18n/vi/glossary.yaml`; the split into one file for each shelf comes with v0.2.0. Sources in order: the programme of 2018 and its textbooks for school terms; the standard Vietnamese university textbooks for university terms; Vietnamese standards (TCVN) for units and hazard statements. A research term with no Vietnamese word in use keeps the English word in italics, with a short explanation at first use. Terms of mathematics and physics come from the glossaries of the sister projects.

Terms that need care from the first day, because everyday Vietnamese or an older book uses them in another sense: chất (substance), hợp chất (compound), hỗn hợp (mixture), lượng chất (amount of substance), khối lượng mol (molar mass), nồng độ (concentration), hoạt độ (activity), cân bằng (equilibrium), tốc độ phản ứng (rate of reaction), độ tan (solubility), chất khử and chất oxi hoá.

## Rules for both languages

1. The decimal mark follows the language: a point in English, a comma in Vietnamese. `chb` sets it.
2. Units and symbols are the same.
3. Names of people keep their own spelling.
4. The hazard statements use the official text of the GHS in each language, never a new translation.
5. Safety boxes are translated first and read twice.
6. Labels of figures come from sidecar files. A figure is looked at in both languages, because Vietnamese words are longer.
7. The emergency number in every Vietnamese safety box is 115 first, and 113 if 115 cannot be reached. The line is copied from the home lab of "How Fast?" and not written again:

   > **Nếu có chuyện không ổn, hãy gọi trung tâm chống độc hoặc số cấp cứu của nước bạn. Ở Việt Nam, hãy gọi 115, và nếu không gọi được thì gọi 113.** Từ năm 2026, ba số 113, 114 và 115 đang được gộp dần thành một số 113.

   The reason is Decision 1166/QĐ-TTg of 29 June 2026, which joins 113, 114 and 115 into the one number 113 in two stages, up to 2027 and from 2027 to 2028. The text of the decision was read whole on 28 December 2026 in the [copy of LuatVietnam](https://luatvietnam.vn/thong-tin/quyet-dinh-1166-qd-ttg-2026-phe-duyet-de-an-tich-hop-so-dich-vu-khan-cap-439306-d1.html); the signed file was not found on the government portal. Article 1, point 2 says that until the laws and the technical rules are changed and the work is prepared, people use all three numbers 113, 114 and 115, and the calls are led to 113, where medical staff sit too. So the line above agrees with it. The decision gives no day on which 115 stops. Two government pages that report the decision were read on 23 December 2026. [Nghệ An province](https://www.nghean.gov.vn/thong-tin-chi-dao-dieu-hanh/trien-khai-de-an-cua-chinh-phu-ve-tich-hop-cac-so-dich-vu-khan-cap-113-114-115-va-to-chuc-he-tho-1031920) (9 July 2026) says that until the law is changed, a call to 113, 114 or 115 is passed on to 113. [The government's page for Ho Chi Minh City](https://tphcm.chinhphu.vn/trien-khai-tich-hop-cac-so-khan-cap-113-114-115-thanh-tong-dai-dung-chung-113-101261104144918941.htm) (4 November 2026) says that people may still use all three numbers during the change. Neither page gives a day on which 115 stops. Changes to watch: the annex of the decision plans two changed laws for 1 January 2027, and newspapers of 24 to 26 December 2026 say in their headlines that 115 may end on 1 August 2027. The number is looked at again before each release of a Vietnamese book, and when 115 stops, 113 takes its place in all safety boxes in one PR. The result of each look stands in the table of [releasing.md](../releasing.md#the-emergency-number-in-the-vietnamese-books).

## What was hard in the first Vietnamese chapter

"How Fast?" (P2, Chapter 6) was the first chapter to get its whole Vietnamese text. The writer of the next one can save time with this list.

| Where | What went wrong | What to do |
| --- | --- | --- |
| "slope" and "step" | The labels of the figures and the text had two words for each | độ dốc for a slope; giai đoạn for a step of a mechanism, bước for a step of a recipe |
| "half-life" | chu kì bán rã belongs to radioactive decay | chu kì bán huỷ for a reaction |
| "rate law" | định luật tốc độ is a word for word translation, and "chu kỳ" is not the spelling of the school programme | phương trình tốc độ phản ứng and chu kì, as in GDPT 2018 |
| "a constant part", "the same part" | cùng một phần can mean the same piece | cùng một tỉ lệ |
| "order zero" in a yes or no question | "có hợp với bậc không?" asks if it fits the order | "có phù hợp với bậc 0 không?" |
| "meetings that count", "expect", "on the way" | Word for word, chờ đợi and dọc đường sound translated | có tác dụng; "theo bạn, ..."; trong lúc phản ứng diễn ra |
| Numbers in display equations | `chb` compares them with the English, so a bare 2.30 keeps its point | Write the number with `\qty{2.30}{}` in both languages |
| Labels of figures | A Vietnamese label is often longer and runs out of its panel, and no check sees it | Look at each figure as an image, and shorten the label |
| Older names | They were missing at first use, also in a safety box, where the bottle at home has the old name | Go through the first use of each substance at the end |
| Emergency numbers | 113, 114 and 115 are being joined into 113 since 2026, and 115 is still in use | Copy the line of rule 7 above: 115 first, then 113 |

It helped to translate the labels and the two labs first, and to read each section a second time beside the English on another day or by another reader. That reading found no wrong number. It found nearly fifty sentences that were right and still sounded translated.

## What was hard in the whole first volume

The thirteen chapters of P2 gave a second list. Most of these points were found on the second reading, a day or a chapter later, when the page was read without the English beside it.

| Where | What went wrong | What to do |
| --- | --- | --- |
| "reading" of an instrument | số đọc and lần đọc are not used | số chỉ for what the display shows, số đo for one measured value, số liệu for a table |
| "scatter", "uncertainty" | Two or three words for each in one volume | độ phân tán, độ không đảm bảo |
| "run" | chạy for a reaction and for a measurement | lần đo for a measurement, lần chạy chương trình for a program; a reaction diễn ra or xảy ra |
| "blue", "green" | xanh alone can be both | xanh lam, xanh lục, at least at first use in a section |
| "exactly when" in a Lean box | đúng khi can be read as "is right when" | khi và chỉ khi |
| "stands for", "shows" | chỉ before a noun can be read as "only" | là của, cho biết, đánh dấu |
| "ice" and "stone" | đá is both | nước đá, hòn đá |
| "dissolve", "melt" | tan is used for both in daily speech | tan only for dissolving, nóng chảy for melting |
| "Your friend says" | Bạn của bạn stumbles | Một người bạn, then người bạn ấy |
| Sugar in a home lab | The word đường also means a road or a line. The check for materials (H004) stops it in a lab that does not list sugar | vạch, đường thẳng outside the lab block, or another word |
| Large numbers | Vietnamese writes 57 200 where English writes 57,200 | `\qty{57200}{}` in a displayed equation. In a figure the space comes by itself when the number is written as in the English file |
| Lists of decimal numbers | 9,8, 1,3, 8,5 cannot be read | A semicolon between the numbers: 9,8; 1,3; 8,5 |
| Names of axes | A plain word such as "mass" given to `f.axes` with a unit stays English and nothing reports it | Look at each picture. The key in the sidecar is the whole label in `$...$`, as `chb.figlib.physics.quantity` makes it |
| Labels on two lines | The marks above and below the Vietnamese letters touch the next line | More space between the lines in the program of the figure, and draw both languages again |
| Long labels | A long axis title makes the picture too wide (F007) | A shorter label |
| A hash that is renewed after a change in English | The old sentence stays and no check sees it | Compare the sentence itself before the hash is renewed |

One pull request for a whole chapter worked better than four small ones, because words that a later section settles can still be changed in an earlier one.

## Later languages

The structure allows more languages. A new one needs a glossary, a person who knows chemistry in that language, and the author's decision. None is planned before v2.0.0.
