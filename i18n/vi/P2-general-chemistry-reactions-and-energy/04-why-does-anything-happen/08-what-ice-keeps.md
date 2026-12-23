---
title: Nước đá giữ lại gì ở không kelvin
source: content/P2-general-chemistry-reactions-and-energy/04-why-does-anything-happen/08-what-ice-keeps.md
source_hash: adb40f6b
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Ở @sec:why-ice-keeps, một phép cộng bị thiếu \qty{3.37}{J/(mol K)}, và bạn đành phải tin phép cộng của chúng tôi. Ở đây bạn tự làm lấy, từ 29 con số. Với các dải rộng, một máy tính bỏ túi là đủ. Với các dải hẹp, một bảng tính đỡ cho bạn nửa giờ.

## Dự đoán {#sec:why-guess-the-heat}

Bạn làm ấm một mol nước đá từ 0 K đến nhiệt độ nóng chảy của nó. Đường đi có ba chặng: từ 0 đến 100 K, từ 100 đến 200 K, và từ 200 đến 273 K. Chặng nào nhận nhiều nhiệt nhất? Và trên chặng nào entropy tăng nhiều nhất? Hãy viết ra hai câu trả lời.

::: lab lab:why-ice-entropy (Entropy của nước đá là một phép cộng) {kind=data data=iapws-ice-water}

**Các con số.** Đây là nhiệt dung mol của nước đá ở áp suất thường, với $T$ tính bằng K và $C_{p,\mathrm{m}}$ tính bằng J/(mol K).

| $T$ | $C_{p,\mathrm{m}}$ | $T$ | $C_{p,\mathrm{m}}$ | $T$ | $C_{p,\mathrm{m}}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 0,00 | 100 | 15,75 | 200 | 28,25 |
| 10 | 0,27 | 110 | 17,10 | 210 | 29,52 |
| 20 | 2,01 | 120 | 18,40 | 220 | 30,81 |
| 30 | 4,16 | 130 | 19,65 | 230 | 32,10 |
| 40 | 6,09 | 140 | 20,88 | 240 | 33,40 |
| 50 | 7,88 | 150 | 22,09 | 250 | 34,71 |
| 60 | 9,59 | 160 | 23,30 | 260 | 36,03 |
| 70 | 11,24 | 170 | 24,52 | 270 | 37,35 |
| 80 | 12,82 | 180 | 25,75 | 273,15 | 37,77 |
| 90 | 14,32 | 190 | 27,00 |   |   |

Chúng đến từ một công thức [@iapws2009] được làm cho khớp với phép đo của nhiều phòng thí nghiệm. Một chương trình đã tính chúng, và cũng chương trình ấy cho ra đúng các giá trị thử mà tài liệu gốc in kèm. Bạn sẽ không thấy các con số phân tán, vì công thức thì không phân tán. Như thế không có nghĩa là chúng chính xác tuyệt đối: mỗi giá trị có thể sai khoảng 2 phần trăm.

**Việc của bạn.**

1. **Các chiều cao.** Chia mỗi $C_{p,\mathrm{m}}$ cho $T$ của nó. Ở 200 K, đó là $28{,}25/200 = 0{,}1413$. Với 0 K, hãy ghi 0: gần số không, $C_{p,\mathrm{m}}$ giảm theo $T^3$, nên thương giảm theo $T^2$.
2. **Dải rộng.** Chỉ dùng các hàng 0, 50, 100, 150, 200, 250 và 273,15 K. Diện tích của một dải có cạnh trên nằm nghiêng là chiều rộng nhân với trung bình của hai chiều cao. Từ 200 đến 250 K, đó là $50 \times (0{,}1413 + 0{,}1388)/2 = 7{,}00$. Cộng sáu dải lại.
3. **Dải hẹp.** Làm lại với cả 29 hàng. Dải cuối cùng chỉ rộng 3,15 K.
4. **Ba chặng.** Tách tổng của các dải hẹp ở 100 K và ở 200 K. Sau đó cộng nhiệt theo cùng cách ấy, với $C_{p,\mathrm{m}}$ thay cho $C_{p,\mathrm{m}}/T$. Nhìn lại hai dự đoán của bạn.
5. **Lên đến nước ở 25 °C.** Thêm \qty{21.99}{J/(mol K)} cho lúc nước đá tan và \qty{6.59}{J/(mol K)} cho lúc nước ấm lên (@ex:why-water-from-below). So với \qty{69.90}{J/(mol K)}, giá trị đi từ trên xuống, thì còn thiếu bao nhiêu?
6. **Đổ lỗi cho dụng cụ.** Giả sử có một con số đo bị sai, và chính nó gây ra khoảng thiếu. Mọi nhiệt dung của nước đá phải sai bao nhiêu phần trăm? Hoặc nhiệt nóng chảy? Hoặc áp suất của hơi trong @ex:why-water-from-above?
7. **Đổ lỗi cho nước đá.** Giả sử mỗi phân tử có $w$ cách ở 0 K, nên một mol giữ lại $R \ln w$. Với $w$ nào thì vừa đủ khoảng thiếu?

:::

Hãy dừng ở đây cho đến khi trang giấy của bạn đã kín.

## So sánh {#sec:why-lab-compare}

**Các dải.** Sáu dải rộng cho \qty{36.86}{J/(mol K)}, còn 28 dải hẹp cho \qty{37.95}{J/(mol K)}. @fig:why-wide-strips cho thấy các dải rộng hụt ở đâu. Gần như toàn bộ phần hụt nằm ở dải đầu tiên, nơi đường cong uốn đi còn cạnh trên thẳng thì nằm bên dưới nó. Bạn ra khoảng 38,9? Vậy dải cuối của bạn đã rộng 10 K. Một tổng gần 5380 là nhiệt, tính bằng J/mol: bạn quên chia cho $T$.

::: figure fig:why-wide-strips {fig=p2-04-wide-strips width=1}
Diện tích dưới đường $C_{p,\mathrm{m}}/T$ của nước đá, cắt thành sáu dải và thành 28 dải. Cạnh trên thẳng của dải rộng đầu tiên bỏ sót mảnh sẫm màu. Các dải hẹp hầu như không bỏ sót gì.
:::

Dải phải hẹp đến đâu? Các bước 20 K cho khoảng 38,0, nên từ đó xuống bước 10 K tổng thay đổi chưa đến 0,1. So với 3,37 thì rất nhỏ. Mười kelvin đầu tiên là chỗ yếu nhất của bảng. Ở đó một cạnh trên thẳng cho 0,135, còn định luật $T^3$ cho 0,09. Chuyện này cũng không lấp được khoảng thiếu.

**Ba chặng.** @fig:why-shares-of-heat có câu trả lời cho các dự đoán của bạn. Chặng lạnh nhất nhận 14 phần trăm nhiệt mà mang về 34 phần trăm entropy. @sec:why-cold-counts-more nói rằng trong cái lạnh, nhiệt đáng giá hơn, và ở đây bạn thấy hơn bao nhiêu: một jun ở 50 K thêm vào lượng entropy gấp năm lần một jun ở 250 K.

::: figure fig:why-shares-of-heat {fig=p2-04-shares-of-heat width=1}
Một mol nước đá trên đường từ 0 K đến 273,15 K. Thanh trên: nhiệt của từng chặng, tất cả là 5,38 kJ. Thanh dưới: entropy của từng chặng, tất cả là 37,95 J/K.
:::

**Dụng cụ.** Đi từ dưới lên bạn có 66,53, và còn thiếu 3,37. Muốn đủ, mọi nhiệt dung phải cao hơn 9 phần trăm, trong khi độ không đảm bảo của chúng là 2 phần trăm. Hoặc nhiệt nóng chảy phải cao hơn 15 phần trăm. Hoặc hơi phải có áp suất 4,75 kPa thay vì 3,17, tức là gấp rưỡi. Sai số nào trong số này cũng quá lớn với một phòng thí nghiệm cẩn thận.

**Nước đá.** Từ $R \ln w = \qty{3.37}{J/(mol K)}$ bạn được $w = 1{,}50$. @fig:why-ways-in-ice đặt nó bên cạnh những số cách khác.

::: figure fig:why-ways-in-ice {fig=p2-04-ways-in-ice width=1}
Một mol nước đá sẽ giữ lại bao nhiêu nếu mỗi phân tử có $w$ cách ở 0 K. Dải màu là khoảng thiếu mà bạn tìm được, với độ không đảm bảo 0,2 J/(mol K) về mỗi phía. Chỉ có $w = 3/2$ nằm trong đó.
:::

Nếu mỗi phân tử được chọn giữa hai tư thế thì $w$ bằng 2, và dải màu loại bỏ khả năng ấy. Cả sáu hoạ tiết của @fig:why-residual-entropy sẽ cho 14,9, ở tận ngoài hình vẽ. Các phân tử cạnh nhau có chung đường nối, nên mỗi phân tử chỉ còn được 3/2. Một cách rưỡi nghe thật lạ. Nhưng phép đếm là của cả tinh thể, không phải của một phân tử. Một tinh thể gồm 100 phân tử có $(3/2)^{100}$ cách, tức là khoảng $4\times10^{17}$ hoạ tiết.

## Điều mà phép cộng này không nói được {#sec:why-lab-limits}

Một cột số trơn tru giấu đi lai lịch của nó. Tài liệu gốc nói rằng các giá trị đo được từ 60 K đến 100 K phân tán nhiều hơn mức mà các phòng thí nghiệm đã dự đoán. Những dải cao nhất trong bảng của bạn nằm đúng ở khoảng này, nên một thí nghiệm mới nên bắt đầu từ đó. Công thức cũng đã biết trước một giá trị của bảng cho entropy của nước khi nó được làm cho khớp, như @sec:why-ice-keeps đã nói. Muốn một phép thử thật sự độc lập, bạn cần các số đo của một phòng thí nghiệm duy nhất. Bảng số năm 1936 nằm trong một bài báo không mở, và chúng tôi chưa nhìn thấy nó.

Và dải màu thì rộng. Phép đếm đơn giản cho 3,37, phép đếm kĩ hơn cho 3,41, và cả hai đều nằm trong đó. Thí nghiệm này phân biệt được 3/2 với 2. Nó không phân biệt được 1,500 với 1,507.
