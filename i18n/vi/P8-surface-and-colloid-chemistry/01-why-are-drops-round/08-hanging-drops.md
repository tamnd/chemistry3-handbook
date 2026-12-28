---
title: Hai trăm năm mươi bức ảnh của một giọt nước
source: content/P8-surface-and-colloid-chemistry/01-why-are-drops-round/08-hanging-drops.md
source_hash: c2d23c46
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần các bảng dưới đây và một máy tính bỏ túi, hoặc một bảng tính và tệp `data/P8/hanging-drops`. Các con số lấy từ một bộ dữ liệu mở [@pfeufer2023]. Một chương trình đã lấy chúng ra khỏi các tệp. Chưa có người nào đối chiếu chúng với các tệp ấy.

## Câu hỏi {#sec:dro-hanging-drops}

Một máy ảnh nhìn một giọt nước treo ở đầu một cây kim. Cứ vài giây, một chương trình khớp đường viền của giọt và in ra một sức căng (@sec:dro-a-picture). Nó in ra bốn chữ số. Bạn sẽ tin những con số nào trong đó?

::: lab lab:dro-hanging-drops (Bạn tin những con số nào?) {kind=data data=P8/hanging-drops materials=none}

Bảng thứ nhất có 14 trong số 273 bức ảnh chụp nước sạch. $V$ là thể tích mà chương trình tìm ra. Các tệp không ghi nước ấm bao nhiêu độ.

| bức ảnh | thời gian, s | $V$, µL | $\gamma$, mN/m |
| ------------ | ------------ | ------------ | ------------ |
| 1063 | 0 | 0,75 | 43,26 |
| 1065 | 3 | 1,26 | 30,88 |
| 1067 | 7 | 2,48 | 38,25 |
| 1069 | 11 | 4,10 | 46,12 |
| 1078 | 42 | 13,80 | 54,81 |
| 1082 | 58 | 13,80 | 54,70 |
| 1091 | 93 | 13,83 | 54,66 |
| 1109 | 167 | 5458,31 | 2944,48 |
| 1133 | 291 | 22,31 | 75,03 |
| 1157 | 397 | 22,34 | 74,40 |
| 1181 | 503 | 22,34 | 74,84 |
| 1205 | 611 | 22,33 | 74,75 |
| 1253 | 831 | 22,34 | 74,52 |
| 1325 | 1183 | 22,25 | 75,02 |

Bảng thứ hai dành cho nước có một lượng nhỏ một loại phân tử mang cái đuôi dài kị nước. Giọt này luôn có 17,2 µL.

| thời gian, s | 1005 | 1255 | 1505 | 1755 | 2005 | 2255 | 2505 | 2755 |
| ------- | ------- | ------- | ------- | ------- | ------- | ------- | ------- | ------- |
| $\gamma$, mN/m | 48,6 | 47,9 | 47,2 | 46,6 | 46,1 | 45,6 | 45,2 | 44,9 |

**Việc của bạn.**

1. Lúc đầu hãy nhìn riêng các thể tích. Hàng nào không thể là một giọt treo ở cây kim 2 mm, hoặc không thể cho biết sức căng? Hãy nêu lí do cho từng hàng. Quyết định điều này *trước* khi bạn nhìn các sức căng.
2. Hãy tính bán kính của một quả cầu 1,26 µL. Chia cho độ dài mao dẫn, 2,7 mm, rồi bình phương kết quả. Con số này nói gì về hàng 1065?
3. Các hàng còn lại tạo thành hai nhóm. Hãy cho trung bình và độ phân tán của từng nhóm.
4. Nước tinh khiết có 72,74 mN/m ở 20 °C và 74,94 mN/m ở 5 °C (@sec:dro-the-line-falls). Nhóm nào hợp với giá trị nào?
5. Giả sử nước ở 20 °C và chỉ có thang độ dài của các bức ảnh là sai. Trong nhóm thứ hai, độ dài đã sai bao nhiêu?
6. Hãy vẽ bảng thứ hai thành đồ thị. Bạn có in ra một giá trị cuối cùng cho giọt này không?

:::

Hãy tự làm phần của bạn trước. Phần còn lại của trang là kết quả của chúng tôi.

## So sánh

::: figure fig:dro-pendant-drop-data {fig=p8-01-pendant-drop-data width=1}
Toàn bộ 273 bức ảnh chụp nước sạch, và giọt có các đuôi kị nước. Đường xám là giá trị của nước tinh khiết ở 20 °C. Bảy bức ảnh có thể tích vô lí nằm ngoài thang đo. Số liệu: R. A. Pfeufer, CC BY 4.0.
:::

**Những hàng bị loại.** Bức ảnh 1109 có thể tích 5,5 mL. Đó là một thìa cà phê, và không cây kim nào giữ nổi. Phép khớp đã hỏng, và sức căng 2944 mN/m của nó cũng vô nghĩa. Bốn hàng đầu là một giọt còn đang lớn. Một giọt nhỏ như thế gần như là quả cầu, dù sức căng của nó là bao nhiêu.

**Một giọt nhỏ tròn đến mức nào?** Một quả cầu 1,26 µL có bán kính 0,67 mm. Chia cho 2,7 mm thì được 0,25, và bình phương là 0,06. Con số này so trọng lượng với bề mặt (@sec:dro-weight-wants-it-flat). Trọng lượng chỉ làm đường viền của giọt này cong lệch đi vài phần trăm. Chương trình phải đọc sức căng từ chỗ cong nhỏ ấy, nên một sai số nhỏ của bức ảnh trở thành một sai số lớn của $\gamma$. Bốn hàng đầu nhảy lung tung giữa 31 và 46, và điều đó cho thấy rõ.

**Hai nhóm.** Ba bức ảnh ở 13,8 µL có trung bình 54,7 với độ phân tán khoảng 0,1. Trong cả tệp có 27 bức ảnh như thế, và chúng cho 54,7 ± 0,2. Sáu bức ảnh ở 22,3 µL có trung bình 74,8 với độ phân tán khoảng 0,3. Trong cả tệp có 223 bức, và 221 bức trong đó cho 74,9 ± 0,2.

**Nhóm nào đúng?** Hãy nhìn nhóm thứ nhất. Nó lặp lại rất tốt, và nó sai với nước tinh khiết: sức căng ấy hợp với nước ở khoảng 120 °C. *Độ phân tán nhỏ không chứng tỏ rằng một giá trị là đúng.* Nó chỉ cho thấy lần nào cũng gặp lại cùng một sai số. Vì sao giọt đầu tiên cho 55? Tệp không nói, và chúng tôi không biết. Một vết dầu trên cây kim sẽ làm kết quả lệch theo hướng này. Một giọt mà chương trình nhìn không rõ cũng thế.

Nhóm thứ hai nằm giữa 20 °C và 5 °C, sát giá trị của 5 °C. Nhưng một căn phòng 5 °C không phải là phòng thí nghiệm bình thường. Một lí do khác có vẻ đúng hơn.

**Một sai số nhỏ về độ dài.** Giả sử nước ở 20 °C. Khi ấy 74,8 cao hơn 2,8 phần trăm. Sức căng đi theo bình phương của độ dài, nên thang của bức ảnh sai theo căn bậc hai, $\sqrt{1{,}028} = 1{,}014$. Sai 1,4 phần trăm là 0,03 mm trong 2,11 mm của cây kim. Điều ấy rất dễ xảy ra. Đây là một lời đoán khớp với số liệu, chứ không phải một chứng minh.

**Giọt có các đuôi.** Sức căng giảm từ 48,6 xuống 44,9 trong nửa giờ, và mỗi bước lại nhỏ hơn bước trước một chút: 0,7; 0,7; 0,6; 0,5; 0,5; 0,4; 0,3. Đến cuối nó vẫn còn giảm. Vì thế một báo cáo trung thực ghi cả giá trị lẫn thời gian, "44,9 mN/m sau 46 phút", và không ghi giá trị cuối cùng nào. Các phân tử làm gì trong nửa giờ ấy, đó là câu chuyện của Chương 4.

## Nếu số của bạn lạ

| Điều bạn thấy | Có lẽ là do |
| ------------------------ | ------------------------ |
| bán kính của quả cầu là 6,7 mm | 1 µL là 1 mm³, không phải 1 cm³ |
| sai số độ dài là 2,8 phần trăm | bạn quên lấy căn bậc hai |
| độ phân tán của nhóm thứ nhất là 10 mN/m | giọt đang lớn vẫn còn lẫn trong đó |

## Thay đổi một điều

- Hãy lấy trung vị của cả 14 hàng trong bảng thứ nhất mà không loại hàng nào. Nó cách trung bình của nhóm thứ hai bao xa? Trung vị tha thứ được điều gì, và điều gì thì không?
- Trong tệp có bức ảnh 1086 với 22,20 µL và 20,72 mN/m, nằm ngay giữa nhóm thứ nhất. Bạn sẽ loại nó theo quy tắc nào?
- Hãy dùng cách lấy tỉ số: giọt nước sạch thứ hai ứng với 72,7. Vậy giọt có các đuôi có bao nhiêu sau 46 phút?
