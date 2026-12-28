---
title: Vì sao là năm mươi chín?
source: content/P7-electrochemistry/05-the-nernst-equation/02-why-fifty-nine.md
source_hash: a62a1162
translator: agent:vi-2026-12
reviewed_by: ""
---

"Năm mươi chín milivôn cho mỗi đơn vị pH", tờ giấy trong hộp của một máy đo pH ghi như vậy. "Sáu mươi milivôn cho mỗi hệ số mười, và không bao giờ ít hơn", người kĩ sư thử transistor nói như vậy [@wikipediasubthreshold2026]. Hai người chưa hề gặp nhau, và một người chẳng có chút nước nào. Ai đã cho họ cùng một con số?

## Nhiệt, đếm bằng vôn {#sec:nst-heat-in-volts}

Hãy nhìn hệ số trong định luật. Trong đó không có bạc, không có nước và không có nồng độ:
$$ \frac{RT}{F} = \frac{\qty{8.314}{J/(K mol)} \times \qty{298.15}{K}}{\qty{96485}{C/mol}} = \qty{25.69}{mV}. $$
Chia $R$ và $F$ cho số Avogadro, và nó là $k_\mathrm{B}T/e$: cỡ năng lượng nhiệt thông thường của một hạt, chia cho điện tích của một electron. Đó là điện áp đẩy được một điện tích đơn mạnh ngang với nhiệt. Ta đã gặp nó trong đám mây ion, ở @eq:com-chance, và trong lớp điện kép (@law:lay-flat-cloud).

::: figure fig:nst-heat-against-volts {fig=p7-05-heat-against-volts width=1}
Bao nhiêu điện tích đơn leo được một bậc điện thế nhờ nhiệt của chúng. Ở 25,7 mV thì cứ 2,7 hạt có một. Ở 59,2 mV thì cứ mười hạt có một. Tính cho 25 °C.
:::

Người ta đếm theo mười chứ không theo luỹ thừa của e. Vậy hãy nhân với $\ln10 = 2{,}303$, và nó đây rồi: $25{,}69 \times 2{,}303 = \qty{59.16}{mV}$. Bậc 59 mV là cái bậc mà một phần mười đám đông leo được. Trong nước, đó là một phần mười số ion, còn trong transistor là một phần mười số electron. Con số này không đến từ hoá học. Nó đến từ nhiệt và từ độ lớn của một điện tích.

Vậy nó phải tăng theo nhiệt độ, thành một đường thẳng đi qua độ 0 tuyệt đối. Có đúng thế không?

## Lấy hệ số ra khỏi một bảng số {#sec:nst-factor-measured}

Bảng số năm 1954 trả lời được. Nó có cái pin này ở 0,001 và ở 0,01 mol/kg, cách nhau một hệ số mười. Acid đứng ở cả hai điện cực. Như @sec:nst-two-borders sẽ cho thấy, mỗi điện cực cộng thêm một lần hệ số. Vậy một nửa hiệu của hai hàng phải là số milivôn của hệ số mười. Ở 25 °C ta được
$$ \tfrac12\,(\qty{579.09}{} - \qty{464.12}{}) = \qty{57.49}{mV}. $$
Số này nhỏ hơn 1,7 mV. Bạn biết vì sao: trong acid đặc hơn, đám mây của các ion dày đặc hơn, nên chúng không được tính là mười. Định luật có cỡ ion (@law:com-with-size) nói rằng chúng chỉ được tính là 9,37. Logarit của số này nhỏ hơn một, theo hệ số 0,9715, và $57{,}49/0{,}9715 = \qty{59.17}{mV}$.

| $t$, °C | một nửa của hiệu, mV | có kể đám mây, mV | $\frac{RT}{F}\ln10$, mV |
| --- | --- | --- | --- |
| 0 | 52,72 | 54,20 | 54,20 |
| 10 | 54,64 | 56,20 | 56,18 |
| 25 | 57,49 | 59,17 | 59,16 |
| 40 | 60,35 | 62,17 | 62,14 |
| 60 | 64,16 | 66,16 | 66,10 |
| 90 | 69,75 | 72,08 | 72,06 |

::: figure fig:nst-factor-with-temperature {fig=p7-05-factor-with-temperature width=1}
Số milivôn của hệ số mười theo nhiệt độ. Vòng rỗng: một nửa hiệu của hai hàng trong bảng. Chấm đặc: cũng số ấy sau khi đã lấy đám mây ra. Đường thẳng là $\frac{RT}{F}\ln10$, không có gì được chỉnh cho khớp. Số liệu từ [@bates1954].
:::

Suốt 90 độ, các chấm không rời đường thẳng quá 0,06 mV. Bạn đừng vội thán phục. Các tác giả đã làm trơn bảng số của họ, và họ làm việc ấy bằng chính định luật này cùng một đám mây cùng loại. Vậy các chấm cho thấy bảng số và định luật khớp với nhau. Chúng không phải là mười một nhân chứng độc lập. Các tác giả đã đo 34 cái pin thêm một lần nữa, và chỗ chênh trung bình so với lần đầu là 0,18 mV [@bates1954].

Ở đây cỡ ion 0,50 nm ít quan trọng. Với 0,40 hay 0,60 nm, các giá trị ở 25 °C là 59,24 và 59,11 mV.

## Một điện tích hay hai {#sec:nst-one-or-two}

Với ion đồng, hệ số chỉ lớn bằng một nửa, 29,6 mV. Vì sao ion có *nhiều* điện tích hơn lại được ít hơn? Vì các vôn vẫn phải bù cho cùng 5,7 kJ/mol. Một ion có hai điện tích thì cảm nhận mỗi vôn hai lần, nên chỉ cần một nửa số vôn.

::: figure fig:nst-one-or-two {fig=p7-05-one-or-two width=1}
Hai kim loại trong ion của chúng, theo logarit của hoạt độ. Với bạc, một hệ số mười đáng giá 59,2 mV, với đồng là 29,6 mV. Tính từ định luật, với 0,799 V và 0,340 V.
:::

Điều này có ích. Nếu bạn không biết một phản ứng chuyển bao nhiêu electron, hãy pha loãng một bên mười lần và nhìn đồng hồ. Bước nhảy gần 59 mV nghĩa là một, gần 30 nghĩa là hai. Không cần đến cái cân, và không ai phải biết đó là chất gì. Cách này chỉ dùng được với một cặp chạy nhanh theo cả hai chiều.

Và nó có cái giá của nó. Theo @sec:elc-one-millivolt, sai 1 mV là sai 4 phần trăm hoạt độ khi có một electron, và 8 phần trăm khi có hai. Vôn kế là một cái cân thô có tầm đo cực rộng. Nó không phân biệt được 1,00 với 1,01, nhưng nó phân biệt được $10^{-3}$ với $10^{-16}$ mà không phải đổi thang đo.

## Nó trở lại ở đâu {#sec:nst-where-it-comes-back}

::: figure fig:nst-where-it-comes-back {fig=p7-05-where-it-comes-back width=1}
Một con số và sáu nơi. Mỗi khung nói hệ số mười là mười lần của cái gì. Các số là cho 25 °C, riêng dây thần kinh ở 37 °C.
:::

Hãy xem @fig:nst-where-it-comes-back như một danh sách vài người bạn cũ và vài người sắp gặp. Khi thấy 59, 30 hay 118 mV trong tập này, bạn hãy hỏi hai câu: hệ số mười *của cái gì*, và cho *bao nhiêu điện tích*? Ở Chương 7, một dòng điện tăng mười lần cho khoảng 118 mV, gấp đôi 59. Đó không phải là một điện tích bị cắt đôi. Ở đó chỉ một phần của số vôn giúp được việc, và con số nói phần ấy lớn bao nhiêu.

::: check chk:why-fifty-nine
1. Ở nhiệt độ nào thì hệ số cho một electron bằng đúng 60 mV?
2. Một cái pin có một cặp chưa biết tăng 19,7 mV khi một bên của cặp nhiều lên mười lần. Cặp này chuyển bao nhiêu electron?
3. Trong @fig:nst-factor-with-temperature, các vòng rỗng ở nước nóng nằm xa dưới đường thẳng hơn ở nước lạnh. Cái gì mạnh lên ở đó?
4. Một bạn viết: "Hệ số là $\qty{0.0592}{V}/z$." Câu này thiếu gì?
:::
