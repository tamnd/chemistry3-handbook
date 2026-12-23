---
title: Năm độ đậm của một muối
source: content/A1-quantitative-analysis/10-colour-and-concentration/08-five-strengths-of-one-salt.md
source_hash: 220d322c
translator: agent:vi-2026-12
reviewed_by: ""
---

## Một muối để thử máy {#sec:bee-five-strengths}

Làm sao bạn tìm ra một cái máy có nói thật về một ánh sáng hay không? Bạn đặt vào nó một thứ đã biết độ hấp thụ. Vào những năm 1970, Cục Tiêu chuẩn Quốc gia (National Bureau of Standards) của Hoa Kỳ bán một muối để làm việc này, potassium dichromate, $\ce{K2Cr2O7}$. Trước khi bán được nó, phải có người đo nó tốt đến mức có thể, bằng một cái máy do chính cục này làm ra. Kết quả nằm trong một báo cáo năm 1977 [@nbs26054], và trong đó có một điều bất ngờ.

Báo cáo cho độ hấp thụ trong một cuvette 1 cm, chia cho nồng độ tính bằng g/kg. Chúng ta gọi con số này là $a$. Nếu định luật Beer-Lambert đúng thì $a$ như nhau ở mọi nồng độ. Nó là độ dốc của đường thẳng, và một độ dốc không dính dáng gì đến việc bạn đi trên đó bao xa. Một câu hỏi dẫn đường cho bạn: *đường thẳng có bị cong không, và nếu có thì ai làm cong nó, cái máy hay muối?*

Bạn cần một cây bút chì và một cái máy tính. Các hợp chất của chromium(VI) thì độc, và chúng có thể gây ung thư. Vì vậy không ai cầm đến muối này cho bài thực hành. Bạn chỉ làm việc với các con số.

::: lab lab:bee-five-strengths (Năm độ đậm của một muối) {kind=data data=nbs-dichromate}

Mỗi con số là trung bình của sáu dung dịch. Đơn vị là kg/(g cm). Dung môi là nước với một ít perchloric acid.

| Muối (mg/kg) | 235 nm | 257 nm | 313 nm | 322 nm | 345 nm | 350 nm |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 20,180 | 12,263 | 14,263 | 4,803 | 5,854 | 10,608 | 10,674 |
| 40,363 | 12,302 | 14,317 | 4,814 | 5,852 | 10,600 | 10,681 |
| 60,417 | 12,346 | 14,371 | 4,815 | 5,843 | 10,596 | 10,688 |
| 80,668 | 12,394 | 14,448 | 4,822 | 5,839 | 10,602 | 10,704 |
| 100,713 | 12,435 | 14,484 | 4,826 | 5,832 | 10,602 | 10,712 |

Một dung dịch riêng lẻ phân tán từ 0,002 đến 0,013 theo đơn vị này.

1. *Nhìn.* Từ hàng đầu đến hàng cuối, $a$ thay đổi bao nhiêu phần trăm, ở mỗi bước sóng trong sáu bước sóng? Nó tăng ở đâu, giảm ở đâu, và đứng yên ở đâu?
2. *Có phải do may rủi không?* Hãy lấy 235 nm. Độ phân tán của trung bình sáu dung dịch lớn nhất là bao nhiêu? Sự thay đổi lớn gấp bao nhiêu lần chừng ấy?
3. *Đoán.* Ánh sáng lạc và một dải rộng làm số chỉ thấp đi, và trong một mẫu tối thì càng thấp hơn. Chúng giải thích được những cột nào của bảng? Những cột nào thì không?
4. *Hai dạng.* Trong nước có một ít acid, hai ion chia nhau chromium:
$$ \ce{2 HCrO4^- <=> Cr2O7^2- + H2O} . $$
Phía nào thắng khi dung dịch đậm lên? Báo cáo tính tỉ phần chromium nằm trong $\ce{Cr2O7^2-}$, từ một hằng số cân bằng mà những người khác đã đo: 0,90; 1,78; 2,62; 3,44 và 4,23 phần trăm. Hãy vẽ $a$ ở 235 nm và ở 257 nm theo tỉ phần này. Bạn thấy gì?
5. *Đi tiếp dọc theo đường thẳng.* Hãy đọc xem đường của 235 nm gặp tỉ phần 0 ở đâu. Con số này là gì? Và ở 100 phần trăm thì đường ấy cho bao nhiêu?
6. *Một bước sóng tốt.* Bạn phải thử xem một cái máy thẳng đến đâu, bằng muối này. Bạn lấy bước sóng nào trong sáu bước sóng, và vì sao?

:::

::: figure fig:bee-lab-dichromate {fig=a1-10-lab-five-strengths width=1}
Các trục cho bước 4, với sự thay đổi của $a$ tính bằng phần trăm kể từ hàng đầu. Các điểm của 345 nm đã được vẽ sẵn cho bạn. Số liệu từ [@nbs26054].
:::

## So sánh {#sec:bee-strengths-compare}

**Nhìn.** Từ 20 đến 100 mg/kg, sự thay đổi là +1,40 phần trăm ở 235 nm, +1,55 ở 257, +0,48 ở 313, −0,38 ở 322, −0,06 ở 345 và +0,36 ở 350 nm.

**May rủi.** Một trung bình của sáu dung dịch phân tán nhiều nhất là $0{,}013/\sqrt6 = 0{,}005$. Sự thay đổi là 0,172, lớn gấp hơn ba mươi lần. Và nó đi lên ở mọi bước. Đây không phải là may rủi. Nhưng nó nhỏ! Một đường chuẩn vẽ bằng tay sẽ không cho thấy nó.

**Đoán.** Khi muối đậm lên, ánh sáng lạc và một dải rộng chỉ có thể làm $a$ nhỏ đi. Vậy chúng có thể giải thích cột 322 nm. Chúng không giải thích được một sự tăng. Có người có thể nói: "Cái máy sai một kiểu ở 235 nm và một kiểu khác ở 322 nm." Nhưng cũng năm dung dịch ấy đã vào cũng cái máy ấy. Câu trả lời đơn giản hơn là chính các dung dịch không phải là cùng một chất ở năm độ đậm.

**Hai dạng.** Trong một dung dịch đậm, hai ion gặp nhau dễ hơn, nên nhiều chromium hơn nằm trong $\ce{Cr2O7^2-}$. Khi vẽ theo tỉ phần, các điểm của 235 nm nằm trên một đường thẳng, và không điểm nào cách nó quá 0,004. Chừng ấy nằm trong độ phân tán. Với 257 nm thì là 0,013, nhiều hơn mức độ phân tán cho phép. Một thay đổi 3 phần trăm ở các *tỉ phần* là đủ, vì ion thứ hai lấy nhiều ánh sáng hơn ion thứ nhất ở một số bước sóng, và ít hơn ở những bước sóng khác.

**Dọc theo đường thẳng.** Ở tỉ phần 0, đường của 235 nm cho 12,21. Đây là muối khi tất cả đều là $\ce{HCrO4^-}$, một dung dịch loãng đến mức không ai đo được nó. Ở 100 phần trăm nó cho khoảng 17,5, cho một dung dịch chỉ toàn $\ce{Cr2O7^2-}$. Nhưng đây là đi từ 4 phần trăm đến 100 phần trăm dọc theo một đường mà bạn chỉ biết 3 phần trăm chiều dài. Nếu bạn đổi một điểm đi 0,005 thì đầu mút dời đi khoảng 0,1. Vậy hãy tin con số thứ nhất, và viết con số thứ hai bớt đi một chữ số.

**Một bước sóng tốt.** Hãy lấy 345 nm. Ở đó $a$ giữ nguyên trong vòng khoảng 0,1 phần trăm, nên một cái máy thẳng phải cho một đường thẳng, và báo cáo khuyên dùng phép thử này. Nó ở gần một chỗ cắt, như trong @fig:bee-two-forms, nơi cả hai ion lấy cùng một lượng ánh sáng cho mỗi nguyên tử chromium.

Nhưng hãy xem ai đang im lặng ở đây. Một ít ánh sáng đi qua đi lại giữa các thành của cuvette, và điều này làm số chỉ hơi cao quá, với mẫu nhạt thì càng cao hơn. Chỉ vì lí do ấy thôi, $a$ đã phải *giảm* từ hàng đầu đến hàng cuối, ở mọi bước sóng. Ở 345 nm thì nó không giảm. Các tác giả kết luận rằng ở đó ion thứ hai lấy nhiều ánh sáng hơn ion thứ nhất một chút, và hai hiệu ứng nhỏ ấy triệt tiêu nhau [@nbs26054, pp. 41-42]. Vậy chỗ cắt thật nằm ở một bước sóng hơi ngắn hơn 345 nm, và chỗ cắt kia hơi dưới 322 nm. *Cái máy hay muối?* Ở đây là cả hai, và một cột số không đổi không chứng minh rằng chẳng có gì xảy ra.

**Điều còn để ngỏ.** Các tỉ phần là do tính ra chứ không phải nhìn thấy. Các tác giả lấy hằng số, 32,9 kg/mol, từ một bài báo cũ hơn. Nếu bạn tự tính các tỉ phần từ hằng số ấy, bạn được 0,89 phần trăm cho hàng đầu và 4,14 cho hàng cuối. Báo cáo không nói vì sao các con số của nó hơi cao hơn. (@exr:bee-dichromate-share làm phép tính này.)

## Thay đổi một điều {#sec:bee-strengths-change}

Giả sử cái máy có 0,1 phần trăm ánh sáng lạc và muối không làm gì cả. Ở 257 nm, năm độ hấp thụ sẽ ở gần 0,29; 0,58; 0,86; 1,15 và 1,44, tất cả với độ dốc của hàng đầu. Cái máy sẽ đọc được gì? Hãy dùng @eq:bee-stray, và tính sự thay đổi của $a$ từ hàng đầu đến hàng cuối bằng phần trăm. Nó lớn hơn hay nhỏ hơn 1,55 phần trăm của bảng, và nó mang dấu nào? Vậy một cái máy phải tối đến đâu thì mới có người thấy được hoá học trong muối này?

Hãy làm phép tính trước khi đọc tiếp. Cái máy đọc được 0,2874; 0,5745; 0,8590; 1,1449 và 1,4252. Vậy $a$ *giảm* 0,64 phần trăm, chưa đến một nửa của 1,55 và mang dấu ngược lại. Một sự tăng thật 1,55 phần trăm sẽ trông như 0,86, và hoá học sẽ có vẻ quá yếu. Với 0,01 phần trăm ánh sáng lạc thì sự giảm chỉ là 0,07 phần trăm, và khi ấy bạn có thể tin những gì bạn thấy ở muối.
