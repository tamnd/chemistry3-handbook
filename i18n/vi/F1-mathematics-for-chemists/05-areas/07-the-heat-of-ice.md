---
title: Nhiệt của nước đá, tính bằng tay
source: content/F1-mathematics-for-chemists/05-areas/07-the-heat-of-ice.md
source_hash: c92d85cb
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần trang này, một máy tính bỏ túi và nửa giờ. Không làm ấm gì cả và không có gì bị ướt. Ở @sec:strips, một tổng 25 dải cho nhiệt của nước đá, và bạn đã phải tin vào phép cộng của chúng tôi. Bây giờ bạn tự tính các tổng ấy. Bạn cũng sẽ tìm ra chúng tốt đến đâu mà không phải tra đáp án.

## Đoán trước đã {#sec:are-lab-guess}

Giả sử có người làm mất gần hết cái bảng. Chỉ còn sáu hàng, cứ 50 kelvin một hàng. Tổng tính từ sáu hàng này sẽ lệch bao nhiêu so với tổng tính từ cả 26 hàng đến 270 K? Hãy viết ra một con số đoán, tính bằng phần trăm. Rồi viết con số đoán thứ hai, cho entropy, khi mỗi độ cao được chia cho nhiệt độ của nó trước.

::: lab lab:are-ice (Nhiệt và entropy của nước đá) {kind=data data=iapws-ice-water}

**Các con số.** $C_p$ là nhiệt dung của một mol nước đá, tính bằng J/K, và nhiệt độ $T$ tính bằng K. Sáu hàng ở 20, 70, 120, 170, 220 và 270 K là những hàng còn lại sau khi mất bảng.

| $T$ | $C_p$ | $T$ | $C_p$ | $T$ | $C_p$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 20 | 2,01 | 110 | 17,10 | 200 | 28,25 |
| 30 | 4,16 | 120 | 18,40 | 210 | 29,52 |
| 40 | 6,09 | 130 | 19,65 | 220 | 30,81 |
| 50 | 7,88 | 140 | 20,88 | 230 | 32,10 |
| 60 | 9,59 | 150 | 22,09 | 240 | 33,40 |
| 70 | 11,24 | 160 | 23,30 | 250 | 34,71 |
| 80 | 12,82 | 170 | 24,52 | 260 | 36,03 |
| 90 | 14,32 | 180 | 25,75 | 270 | 37,35 |
| 100 | 15,75 | 190 | 27,00 | 273,15 | 37,77 |

Một chương trình đã tính chúng từ một công thức [@iapws2009], và công thức ấy khớp với phép đo của nhiều phòng thí nghiệm. Vì thế chúng không tản mát. Chính công thức thì có thể lệch khoảng 2 phần trăm.

**Việc của bạn.**

1. **Năm dải rộng.** Dùng sáu hàng. Cộng các độ cao, nhưng chỉ lấy một nửa của độ cao đầu và một nửa của độ cao cuối. Nhân với 50 K. Đó là @eq:are-trapezoid.
2. **Hai mươi lăm dải.** Làm như thế với mọi hàng từ 20 K đến 270 K, rồi nhân với 10 K.
3. **Sai số, tìm từ bên trong.** Hai tổng của bạn là $S'$ và $S$. Các dải của $S$ mỏng hơn năm lần, nên theo @der:are-trapezoid, sai số của $S$ nhỏ hơn 25 lần. Khi đó $S' - S$ gấp 24 lần sai số của $S$. Sai số ấy lớn bao nhiêu? Hãy bỏ nó đi.
4. **Mảnh cuối cùng.** Cộng thêm dải hẹp từ 270 K đến 273,15 K.
5. **Điều gì giới hạn bạn?** Công thức có thể lệch 2 phần trăm. Đó là bao nhiêu jun? Hãy so với sai số của các tổng của bạn.
6. **Đường cong thứ hai.** Chia mỗi độ cao cho nhiệt độ của nó. Với 20 K thì được $2{,}01/20 = 0{,}1005$, tính bằng J/K cho mỗi kelvin. Diện tích dưới đường cong *này* là entropy mà nước đá nhận thêm (@sec:measuring-entropy). Hãy làm lại các bước 1 đến 4.
7. **Cái góc.** Bảng bắt đầu ở 20 K. Với một tinh thể đủ lạnh, $C_p$ giảm như $T^3$. Hãy dùng @eq:are-power chỉ ra rằng khi đó diện tích dưới $C_p/T$ từ 0 K đến 20 K bằng một phần ba của $C_p$ ở 20 K. Cộng nó vào.

:::

Hãy dừng ở đây cho đến khi trang giấy của bạn đã đầy.

## So sánh {#sec:are-lab-compare}

**Nhiệt.** Năm dải cho 5232,5 J và 25 dải cho 5250,4 J. Vậy mất hai mươi hàng chỉ làm lệch 0,3 phần trăm. @fig:are-lab-strips cho thấy vì sao. Trong mỗi dải, đường cong gần như thẳng, và chỉ dải đầu tiên để lại một khe hở mà bạn nhìn thấy được.

::: figure fig:are-lab-strips {fig=f1-05-ice-strips width=0.85}
Nhiệt của nước đá từ sáu hàng của bảng. Các nóc nghiêng chạy ở dưới đường cong một chút, và khe hở rộng nhất ở bên trái.
:::

**Sai số.** Hiệu là 17,9 J, và một phần 24 của nó là 0,7 J. Đường cong phồng lên trên, nên tổng quá nhỏ, và giá trị tốt hơn là 5251,1 J. Ở đây ta được nhìn vào sau tấm màn, vì chương trình biết diện tích dưới chính công thức: đó là 5251,2 J. Bạn chỉ có cái bảng, mà đã đến gần trong vòng 0,1 J.

Cộng dải cuối cùng, 118,3 J, thì nhiệt đến nhiệt độ nóng chảy là 5369 J.

**Giới hạn.** Hai phần trăm của 5369 J là 107 J. Năm dải rộng lệch 19 J. Vậy với câu hỏi này, sáu hàng của bảng là đủ tốt. Thêm dải cũng chẳng được gì khi chính các độ cao chưa được biết chính xác hơn. Điều này đúng cho đa số diện tích trong phòng thí nghiệm: trước hết hãy hỏi các số đo tốt đến đâu, rồi mới chọn quy tắc.

**Entropy.** Đường cong thứ hai cho 35,88 J/K với năm dải và 36,75 J/K với 25 dải, và giá trị tốt hơn là 36,78 J/K. Bây giờ các dải rộng lệch 2,5 phần trăm, khoảng bảy lần nhiều hơn lúc trước, với cùng sáu hàng của cùng cái bảng ấy. @fig:are-lab-over-t cho thấy lí do. Đường cong này leo rất dốc đến một đỉnh ở gần 70 K, và chỉ có một đoạn thẳng cho cả quãng leo ấy.

::: figure fig:are-lab-over-t {fig=f1-05-ice-over-t width=0.85}
Nhiệt dung chia cho nhiệt độ. Diện tích là entropy mà nước đá nhận thêm. Nóc nghiêng của dải rộng đầu tiên cắt mất mảnh màu nâu. Cái góc vẽ nét đứt ở dưới 20 K không có trong bảng.
:::

Vậy câu hỏi "bao nhiêu dải?" không có câu trả lời cho một cái bảng. Nó có câu trả lời cho một *đường cong*. Hãy xem độ dốc thay đổi nhiều nhất ở đâu, rồi đặt các số đo vào đó. @fig:are-lab-every-fifth vẽ sai số của cả hai tổng, từng dải một.

::: figure fig:are-lab-every-fifth {fig=f1-05-ice-every-fifth width=0.85}
Mỗi dải trong năm dải rộng lệch bao nhiêu so với 25 dải hẹp, tính bằng phần trăm của cả diện tích. Ở ba dải cuối, các cột gần bằng không. Vài cột nằm dưới số không, và ở đó dải rộng cho hơi thừa. Với nhiệt thì chỗ nào cũng ít. Với entropy thì gần như tất cả bị mất ở dải đầu tiên.
:::

**Cái góc.** Với $C_p = a\,T^3$, độ cao là $C_p/T = a\,T^2$, và diện tích đến $T$ là $a\,T^3/3 = C_p/3$. Ở 20 K, nó là 0,67 J/K. Tất cả cộng lại, bạn có 36,75 + 0,44 + 0,67 = 37,86 J/K, hoặc 37,89 với giá trị tốt hơn cho các dải.

Tập P2 cũng tính tổng này, và in ra 37,95 J/K (@lab:why-ice-entropy). Ai đúng? P2 bắt đầu ở 0 K và có thêm một hàng, ở 10 K. Chính công thức cho 37,95. Ta mất 0,05 ở cái góc, vì nước đá ở 20 K đã quá ấm đối với định luật $T^3$. Phần 0,05 kia là chỗ hụt của 25 nóc nghiêng dưới một đường cong có đoạn đầu rất dốc. Đó là một phần mười đơn vị trên 38, và ở đây bạn nói được nó đã đi đâu.

## Nếu bạn muốn làm thêm {#sec:are-lab-more}

Hãy bỏ đi cứ hai hàng một hàng của bảng, chứ không phải bốn trong năm hàng. Hãy dự đoán sai số mới của nhiệt trước khi cộng: các dải mỏng hơn 2,5 lần so với các dải rộng, mà các dải rộng lệch 19 J. Khi đó các dải không kết thúc ở 270 K, nên hãy cho mảnh cuối một dải có bề rộng riêng. (Bạn sẽ hụt khoảng 3 J.)
