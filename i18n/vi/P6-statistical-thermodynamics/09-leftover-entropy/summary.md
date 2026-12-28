---
title: Tóm tắt
source: content/P6-statistical-thermodynamics/09-leftover-entropy/summary.md
source_hash: faf456a6
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy bắt đầu @fig:lef-summary từ bên trái, với hai cuốn sổ. Ở mỗi bước, hãy nói cái gì đã đo và cái gì đã đếm.

::: figure fig:lef-summary {fig=p6-09-summary-order-and-memory width=1}
Hai cuốn sổ để lại một khoảng hụt, hai quy tắc để lại một lựa chọn, và phép đếm các lựa chọn lấp đầy khoảng hụt.
:::

- *Một khoảng hụt.* Nhiệt mang 185,4 J/(K mol) vào hơi nước, còn phổ của nó cho 188,7 (@ex:lef-account-from-heats, @ex:lef-account-from-the-molecule). Không dòng riêng lẻ nào của cuốn sổ thứ nhất giấu được 3,3 (@sec:lef-which-line).
- *Hai quy tắc.* Trong nước đá, mỗi đường nối có một nguyên tử hydrogen, và gần mỗi nguyên tử oxygen có hai (@def:lef-ice-rules). Một phân tử đứng riêng có sáu cách.
- *Một phép đếm ngắn.* Mỗi phân tử có bốn cách đặt, và cứ tám thì ba hợp lệ: $W \approx 1{,}5^N$, tức là 3,37 J/(K mol) (@law:lef-pauling). Nó ăn gian ở chỗ các đường nối khép thành vòng (@sec:lef-cheat).
- *Một phép đếm đủ.* Tấm phẳng nhỏ nhất có 18 cách hợp lệ trong 256. Các tấm lớn hơn đi từ 2,06 cách cho mỗi phân tử xuống dần đến 1,5396 (@law:lef-flat-ice). Với nước đá phẳng, phép đếm ngắn thấp hơn thật 2,6 %, còn với nước đá thật thì chừng 0,5 %.
- *Các tinh thể khác.* Một tinh thể biết nhớ khi nằm sai cách chỉ tốn ít, còn ngọn đồi giữa các cách thì cao (@sec:lef-two-ends). Hai cách nằm cho nhiều nhất 5,76 J/(K mol).
- *Đóng băng là chuyện của đồng hồ.* Ở gần 100 K, một phân tử trong nước đá tinh khiết cần hàng giờ để quay, còn ở 72 K có lẽ là hai mươi năm (@ex:lef-how-long). Trong tủ lạnh, nó cần 0,0001 s. Một vết chất xúc tác giúp nước đá tìm được trật tự (@sec:lef-help).
- *Định luật thứ ba.* Ở gần 0 K, entropy là $k\ln W_0$. Nó bằng không chỉ khi còn đúng một cách (@law:lef-third-law).

## Các công thức và giới hạn của chúng

| Công thức | Số | Đúng khi |
| -------------------------------- | ------------ | ------------------------------ |
| $W \approx (3/2)^N$ | @eq:lef-pauling | mỗi điểm có bốn đường nối, hai vào và hai ra; một ước lượng, hơi quá thấp |
| $w = (4/3)^{3/2}$ | @eq:lef-lieb | một tấm phẳng, ô vuông, vô tận; chính xác |
| $S_0 = -Nk\left[x\ln x + (1-x)\ln(1-x)\right]$ | @eq:lef-two-ends | mỗi chỗ có hai cách, đặt ngẫu nhiên |
| $S_0 = k\ln W_0$ | @eq:lef-third-law | ở gần 0 K, với $W_0$ cách không còn đổi qua lại được |

Những con số đáng thuộc lòng. Nước đá giữ lại 3,4 J/(K mol). Mỗi phân tử một cách rưỡi. $R\ln2$ là 5,76.

## Kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $W_0$ | số cách mà một mẫu lạnh không còn đổi qua lại được, không có đơn vị | @law:lef-third-law |
| $S_0$ | entropy dư ở gần 0 K, J/(K mol) | @law:lef-pauling |
| $w$ | số cách cho mỗi phân tử, tức là căn bậc $N$ của $W$, không có đơn vị | @ex:lef-sheets |
| $x$ | tỉ lệ các phân tử nằm theo một cách, không có đơn vị | @law:lef-two-ends |
| $\varepsilon$ | năng lượng mà việc nằm sai cách tốn thêm, J | @ex:lef-carbon-monoxide |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, sau một ngày. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Cuốn sổ từ nước đá đến hơi nước có năm dòng nào, và dòng nào lớn nhất? (@sec:lef-heats)
2. Hai quy tắc của nước đá nói gì, và để ngỏ điều gì? (@sec:lef-two-rules)
3. Số 6/16 trong phép đếm ngắn từ đâu ra? (@sec:lef-three-of-eight)
4. Vì sao phép đếm ngắn kém hơn với một tấm phẳng so với nước đá thật? (@sec:lef-cheat)
5. Muốn nhớ được, một tinh thể phải có hai điều gì? (@sec:lef-two-ends)
6. Vì sao entropy của nước đá ở 10 K khác không, dù tinh thể chỉ nằm theo đúng một cách? (@sec:lef-third-law)
