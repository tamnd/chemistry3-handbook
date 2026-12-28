---
title: Đọc insulin
source: content/B3-molecular-biology-for-chemists/08-the-genetic-code/07-read-insulin.md
source_hash: 4b836dd7
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, giấy kẻ ô và bánh xe của @fig:cdn-two-forms.

## Câu hỏi {#sec:cdn-read-question}

Bạn có đọc được một gen người mà không cần máy tính không? Tôi đoán rằng tôi cần ______ phút cho ba mươi từ.

::: lab lab:cdn-read-insulin (Đọc insulin) {kind=data data=B3/insulin-gene}

Đây là văn bản của gen insulin từ từ đầu tiên đến từ kết thúc, 333 chữ. Các intron đã được bỏ ra [@ensemblinsulin2026]. Nó được viết dưới dạng DNA, vậy hãy đọc T như U. Con số là số thứ tự của chữ đầu tiên trong hàng.

| Chữ | Văn bản |
| ---: | --- |
| 1 | ATGGCCCTGT GGATGCGCCT CCTGCCCCTG CTGGCGCTGC TGGCCCTCTG GGGACCTGAC |
| 61 | CCAGCCGCAG CCTTTGTGAA CCAACACCTG TGCGGCTCAC ACCTGGTGGA AGCTCTCTAC |
| 121 | CTAGTGTGCG GGGAACGAGG CTTCTTCTAC ACACCCAAGA CCCGCCGGGA GGCAGAGGAC |
| 181 | CTGCAGGTGG GGCAGGTGGA GCTGGGCGGG GGCCCTGGTG CAGGCAGCCT GCAGCCCTTG |
| 241 | GCCCTGGAGG GGTCCCTGCA GAAGCGTGGC ATTGTGGAAC AATGCTGTAC CAGCATCTGC |
| 301 | TCCCTCTACC AGCTGGAGAA CTACTGCAAC TAG |

Các khoảng trống sau mỗi mười chữ chỉ dành cho mắt bạn. Chúng không phải là dấu phẩy, và chúng cắt đôi các từ.

**Việc của bạn.**

1. **Chỗ bắt đầu.** ATG xuất hiện ba lần trong văn bản này. Hãy tìm cả ba chỗ. Chỗ nào nằm trong khung của chỗ thứ nhất?
2. **Ba mươi từ.** Chép các chữ từ 1 đến 90 lên giấy kẻ ô, mỗi ô một chữ. Gạch một vạch dưới mỗi từ. Đọc các từ bằng bánh xe và viết kí hiệu một chữ bên dưới mỗi từ.
3. **So sánh.** Mở bản ghi P01308 của UniProt, hoặc xem ở cuối trang này. Bao nhiêu trong ba mươi từ của bạn là đúng? Hãy quay lại từng từ sai. Bạn đã trượt đi một chữ, hay đã đi nhầm trong bánh xe?
4. **Muộn một chữ.** Bắt đầu ở chữ 2 và đọc cho đến khi gặp một từ kết thúc. Đó là từ nào, và nó bắt đầu ở chữ nào?
5. **Hai cặp.** Về sau, tế bào cắt một mảnh ra khỏi protein này. Ở hai bên của mảnh ấy có hai amino acid mang điện tích dương, Arg hoặc Lys, đứng cạnh nhau. Hãy đọc các chữ từ 151 đến 180 và từ 256 đến 273, và tìm cả hai cặp. Hãy để ý khung.
6. **Các mảnh.** 24 amino acid đầu tiên là một tín hiệu và bị cắt đi. Chuỗi B đi từ số 25 đến cặp thứ nhất. Chuỗi A đi từ cặp thứ hai đến hết. B, A và mảnh nằm giữa hai cặp dài bao nhiêu?
:::

::: figure fig:cdn-data-insulin {fig=b3-08-data-insulin-read width=1}
20 từ đầu tiên, với một hàng trống cho phần đọc của bạn.
:::

## Hãy so sánh {#sec:cdn-read-compare}

*Bước 1.* Các chỗ ấy là 1, 13 và 282. Khoảng cách từ 1 đến 13 là 12, và 12 chia hết cho ba. Vậy ATG thứ hai nằm trong khung, và nó là methionine số 5. Khoảng cách từ 1 đến 282 là 281, và 281 không chia hết cho ba. ATG ấy không phải là một từ của gen này. Ba chữ ấy vắt ngang qua hai từ, GAA CAA TGC.

*Bước 2 và 3.* Chuỗi là MALWMRLLPL LALLALWGPD PAAAFVNQHL [@uniprotinsulinhuman2026]. Nếu mọi thứ đúng cho đến một từ nào đó rồi sau đó không còn gì đúng, thì bạn đã làm mất một chữ. Nếu chỉ một amino acid bị sai, thì bạn đã đi nhầm trong bánh xe.

*Bước 4.* TGA, và nó bắt đầu ở chữ 77.

*Bước 5.* Cặp thứ nhất là CGC CGG, Arg và Arg, các chữ từ 163 đến 168. Cặp thứ hai là AAG CGT, Lys và Arg, các chữ từ 262 đến 267.

*Bước 6.* Cặp thứ nhất có số 55 và 56, và cặp thứ hai có số 88 và 89. Chuỗi B có 30 amino acid, từ 25 đến 54. Mảnh ở giữa có 31, từ 57 đến 87. Chuỗi A có 21, từ 90 đến 110. Vậy insulin có 51 amino acid, và hơn một nửa trong số 110 bị cắt đi hoặc cắt ra [@uniprotinsulinhuman2026].

## Những chữ này không làm được gì {#sec:cdn-read-limits}

Văn bản không nói gì về *hình dạng* của protein. Bạn đọc ra một chuỗi, và chuỗi ấy tự gấp lại (tập về protein kể điều đó diễn ra như thế nào). Nó không nói gì về các liên kết giữa hai chuỗi, những liên kết giữ insulin lại với nhau sau nhát cắt. Và không từ nào nói "hãy cắt ở đây". Cặp điện tích dương là dấu hiệu cho một enzyme, không phải cho ribosome.

Bạn cũng không tìm ra gen ấy. Chúng tôi đã cho bạn chữ đầu tiên. Trong một văn bản có ba nghìn triệu chữ, chỗ bắt đầu mới là phần khó (@sec:cdn-find-the-frame).
