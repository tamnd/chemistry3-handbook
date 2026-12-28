---
title: Đếm các chỗ
source: content/B3-molecular-biology-for-chemists/11-cutting-pasting-expressing/07-count-the-places.md
source_hash: 91086150
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một cây thước và một máy tính bỏ túi có phím căn bậc hai.

## Câu hỏi {#sec:gtl-count-question}

@eq:gtl-expected-places đến từ một văn bản mà các chữ nối nhau một cách ngẫu nhiên. Lambda không phải là một văn bản như thế. Nó là một virus, và 48 502 chữ của nó có một lịch sử. *Ngẫu nhiên báo trước tốt đến mức nào những chỗ của bốn từ trong đó?* Tôi đoán rằng ______ trong bốn số đếm nằm trong vòng hai lần độ phân tán của ngẫu nhiên.

::: lab lab:gtl-count-the-places (Đếm các chỗ) {kind=data data=B3/places-in-lambda}

Các chỗ này được đếm trong văn bản mở của lambda [@enalambda2026]. Một chỗ mang số của chữ đầu tiên của nó. Cả bốn từ đều đọc giống nhau trên cả hai mạch, và trong mỗi từ, enzyme cắt sau chữ thứ nhất, hoặc với CTGCAG thì sau chữ thứ năm.

| Từ | Chữ đầu tiên của các chỗ |
| --- | --- |
| GAATTC | 21 226; 26 104; 31 747; 39 168; 44 972 |
| AAGCTT | 23 130; 25 157; 27 479; 36 895; 37 459; 44 141 |
| GTCGAC | 32 745; 33 244 |
| CTGCAG | 28 chỗ, liệt kê trong bảng của bộ dữ liệu |

**Việc của bạn.**

1. **Dự đoán.** @eq:gtl-expected-places báo trước bao nhiêu chỗ cho một từ? Khi chỉ có ngẫu nhiên tác động, một số đếm dao động khoảng bằng căn bậc hai của số dự đoán. Hãy tính cả căn này.
2. **So sánh.** Mỗi số đếm cách số dự đoán bao nhiêu lần độ phân tán ấy?
3. **Cắt.** GAATTC bị cắt sau chữ đầu tiên của nó. DNA trong hạt virus là một sợi có hai đầu. Hãy tính độ dài của sáu mảnh. Cộng chúng lại, và xem có mất gì không.
4. **Vẽ.** Hãy vẽ sáu mảnh thành các băng, xếp theo độ dài, 1 cm cho 2000 cặp. Độ dài trung bình là bao nhiêu?
5. **Khép vòng.** Trong một tế bào, lambda khép thành một vòng. Bây giờ cùng enzyme ấy để lại những mảnh nào?
6. **Nhận xét.** Từ nào hiếm hơn điều bạn tin nếu chỉ có ngẫu nhiên, và từ nào hay gặp hơn?
:::

## Hãy so sánh {#sec:gtl-count-compare}

*Bước 1.* $48\,502/4096 = 11{,}8$, và $\sqrt{11{,}8} = 3{,}4$.

*Bước 2.* GAATTC thấp hơn 2,0 lần độ phân tán, AAGCTT thấp hơn 1,7 lần, GTCGAC thấp hơn 2,9 lần, và CTGCAG cao hơn 4,7 lần.

*Bước 3.* 21 226, 4878, 5643, 7421, 5804 và 3530 cặp. Nhát cắt đầu tiên nằm sau chữ 21 226, và mảnh cuối đi từ nhát cắt cuối đến chữ 48 502. Tổng là 48 502.

*Bước 4.* Trung bình là 8084 cặp. Một mảnh dài hơn hai lần trung bình, và không mảnh nào gần bằng không. Ngẫu nhiên rất rộng rãi với những mảnh dài: khoảng một trong bảy mảnh dài hơn hai lần trung bình (@exr:gtl-mean-length).

*Bước 5.* Năm mảnh. Mảnh đầu và mảnh cuối bây giờ dính liền nhau, và làm thành một mảnh 24 756 cặp. Một vòng có năm nhát cắt cho năm mảnh, còn một sợi có năm nhát cắt cho sáu mảnh.

*Bước 6.* GTCGAC thì hiếm. Do ngẫu nhiên, một từ chỉ có hai chỗ hoặc ít hơn trong một trên 1700 văn bản. CTGCAG thì hay gặp, và do ngẫu nhiên, 28 chỗ trở lên chỉ đến trong một trên 22 000 văn bản.

## Hay chỉ do cách chọn của chúng ta? {#sec:gtl-count-choice}

Chúng tôi đã chọn bốn từ trong số 64. Ai đi tìm những từ lạ thì sẽ tìm thấy vài từ. Vậy cách công bằng là xem tất cả, và bảng của bộ dữ liệu có đủ chúng.

::: figure fig:gtl-data-lambda {fig=b3-11-data-map-of-lambda width=1}
Bên trên: các chỗ của bốn từ dọc theo lambda. Bên dưới: bao nhiêu từ trong số 64 từ có bao nhiêu chỗ. Đường màu xám là điều ngẫu nhiên báo trước cho một văn bản có các chữ hay gặp như nhau. Đếm trong văn bản công khai [@enalambda2026].
:::

Ngẫu nhiên báo trước một ngọn đồi quanh số 12. Các số đếm thật không có ngọn đồi nào như thế. Trong 64 từ có 19 từ chỉ có hai chỗ hoặc ít hơn, trong khi do ngẫu nhiên thì không có lấy một từ nào. Đa số các từ quá hiếm, và vài từ quá hay gặp. Trung bình là 7,2 thay vì 11,8.

Lí do có thể là gì? Không phải tỉ lệ các chữ, vì mỗi chữ trong bốn chữ chiếm gần một phần tư của lambda. Có một ý rất gần. *Một virus có nhiều chỗ để cắt sống rất vất vả trong một vi khuẩn mang kéo.* Đổi một chữ là mất một chỗ, và con cháu của một virus như thế thoát được thường xuyên hơn. Ý này khớp, nhưng cái bảng không chứng minh nó. Chúng tôi chưa đọc nghiên cứu nào về việc này. Và khi đó vì sao CTGCAG lại hay gặp đến thế? Bạn sẽ kiểm tra ý này bằng cách nào? Hãy nghĩ đến những từ mà một enzyme nào đó trong *E. coli* cắt, đến những từ mà không enzyme nào cắt, và đến văn bản của một virus khác.

*Đó là chỗ hữu ích của một quy tắc ngẫu nhiên.* Nó hiếm khi là sự thật về một văn bản. Nó là đường mốc, và nhờ nó ta thấy rằng có điều gì đó đang diễn ra.
