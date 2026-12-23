---
title: Năm lần chạy, một hỗn hợp
source: content/P4-chemical-kinetics/14-back-and-forth/07-five-runs.md
source_hash: 74fc8049
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một bài thực hành trên giấy.** Bạn cần một cây bút chì, một cái thước và một bảng tính. Bản ghi được cho tự do, và do những người khác làm ra [@agostini2026]. Chúng tôi không làm thí nghiệm này.

## Một bản ghi và một mức {#sec:osc-record}

@fig:osc-opening đã cho thấy mười hai giây. Đây là ba mươi giây của cùng bình đo ấy.

::: figure fig:osc-record {fig=p4-14-record-of-a-cell width=1}
Lần chạy 1 từ giây 600 đến giây 630: điện áp giữa hai điện cực, cứ một phần năm giây lấy một giá trị trung bình. Điện áp vọt lên rồi tụt xuống. Trên đường đi lên trở lại, nó nghỉ một thoáng trên một bờ vai ở gần 610 mV, rồi nhảy.
:::

Một lượt dài bao lâu? Phải nói rõ một lượt là gì thì mới đếm được. Đỉnh là một mốc kém, vì nó bằng phẳng và trôi dần. Một mức thì tốt hơn. Hãy kẻ một vạch ở 650 mV và đếm từng chỗ đường cong đi *lên* qua đó.

::: figure fig:osc-count {fig=p4-14-count-the-rounds width=1 interactive=count-the-rounds}
Một phút của lần chạy 1 và một mức ở 650 mV. Đường cong đi lên qua đó mười hai lần. Hãy dời mức ấy: trong một khoảng rộng, số đếm vẫn thế. Gần các đỉnh và gần các chỗ thấp thì nó loạn lên.
:::

::: example ex:osc-five-runs (Một phút, mười hai chỗ cắt)
Trong phút này, chu kì của lần chạy 1 là bao nhiêu?

*Ý đầu tiên.* Mười hai lượt trong 60 s, vậy mỗi lượt 5,0 s. Nhưng phút ấy không bắt đầu và không kết thúc đúng ở một chỗ cắt, và hai mẩu ở hai đầu không được tính vào đâu cả.

*Cách tốt hơn.* Chỗ cắt thứ nhất ở 600,7 s và chỗ thứ mười hai ở 657,7 s. Giữa mười hai chỗ cắt có mười một lượt: $57{,}0/11 = 5{,}18$ s.

*Kiểm tra bằng một mức khác.* Ở 610 mV và ở 700 mV cũng có mười hai chỗ cắt, và giá trị trung bình là 5,18 s và 5,19 s. Câu trả lời không tuỳ vào mức mà ta chọn.
:::

Đây là hàng rào có mười hai cái cọc và mười một khoảng trống. Ở đây nó làm người mới học sai mất bốn phần trăm.

## Năm lần như nhau {#sec:osc-five-times}

Từ tháng Sáu đến tháng Chín năm 2026, các tác giả pha cùng một hỗn hợp năm lần, để làm đối chứng cho những thí nghiệm khác. Nếu dao động là của hỗn hợp thì năm lần phải khớp nhau. Chúng có khớp không?

::: figure fig:osc-five-runs {fig=p4-14-five-runs width=1}
Chu kì của từng lượt, tính bằng giây, theo thời gian, cho năm lần chạy. Vạch và con số là trung vị của lần chạy. Chúng tôi lấy các lượt từ danh sách đỉnh của các tác giả.
:::

::: lab lab:osc-five-runs (Năm lần chạy, một hỗn hợp) {kind=data data=bz-cell}

Ở đây mọi việc đều làm với các con số. Trang này không nói hỗn hợp được pha thế nào, và đó không phải là việc để làm ở nhà.

**Cái bảng.** Trung vị của chu kì, tính bằng giây, cho mỗi 150 giây của một lần chạy. Chương trình lập ra bảng này nằm trong thư mục của các hình.

| Lần chạy | 0 đến 150 s | đến 300 s | đến 450 s | đến 600 s | đến 750 s | đến 900 s | Cả lần chạy |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 6,59 | 5,96 | 5,54 | 5,40 | 5,24 | 5,45 | 5,51 |
| 2 | 6,26 | 5,95 | 5,70 | 5,24 | 5,18 | 5,36 | 5,46 |
| 3 | 6,27 | 5,96 | 5,90 | 5,58 | 5,34 | 5,48 | 5,73 |
| 4 | 6,50 | 5,63 | 5,17 | 5,07 | 5,16 | 5,52 | 5,33 |
| 5 | 7,30 | 6,56 | 6,30 | 6,03 | 6,00 | 6,30 | 6,25 |

**Việc của bạn.**

1. **Đếm.** Dùng @fig:osc-lab-period. Kẻ một mức ở 650 mV, đếm các chỗ cắt theo chiều đi lên, và đọc thời điểm đầu tiên và cuối cùng. Tính chu kì của lần chạy 5 trong phút này.
2. **Một mức tồi.** Bây giờ kẻ mức ở 628 mV. Ở một vài bờ vai có chuyện gì, và một chương trình cẩu thả sẽ in ra chu kì nào?
3. **Tuổi của một lần chạy.** Vẽ sáu con số của mỗi lần chạy theo thời gian. Mỗi lần chạy nhanh nhất ở phần nào? Phần đầu chậm hơn phần nhanh nhất bao nhiêu phần trăm?
4. **Giữa các lần chạy.** Tính trung bình và độ lệch chuẩn của năm con số ở cột cuối. So với độ phân tán trong một lần chạy, chừng 0,2 s quanh sự trôi chậm của nó.
5. **Kẻ khác thường.** Bỏ lần chạy 5 ra rồi làm lại bước 4. Lần chạy 5 cách bốn lần kia bao nhiêu độ lệch chuẩn mới này? Bạn có được vứt nó đi không?
6. **Câu của bạn.** Viết một câu có chu kì của hỗn hợp này, có dấu ± và có nói dấu ấy gồm những gì.

:::

::: figure fig:osc-lab-period {fig=p4-14-data-lab-period width=1}
Cho bước 1 và bước 2. Một phút của lần chạy 5, cứ 5 giây có một vạch.
:::

## So sánh

Hãy tự làm trước đã. Đây là các con số của chúng tôi.

- **Đếm:** mười chỗ cắt, từ 601,1 đến 655,0 s. Chín lượt trong 53,9 s cho 5,99 s.
- **Một mức tồi:** ở 628 mV, đường cong đi lên qua mức mười một lần, vì một bờ vai, ở giây 630, có một chỗ nhô nhỏ của riêng nó. Chương trình sẽ in 5,36 s, ngắn hơn mười phần trăm, mà không hề đỏ mặt.
- **Tuổi của một lần chạy:** bốn lần chạy nhanh nhất từ 600 đến 750 s, và lần chạy 4 nhanh nhất từ 450 đến 600 s. Phần đầu chậm hơn 26, 21, 17, 28 và 22 phần trăm.
- **Giữa các lần chạy:** 5,66 ± 0,36 s cho một lần chạy. Trong một lần chạy, các lượt phân tán 0,2 s, và trung vị của chừng 150 lượt thì được biết chính xác hơn thế nhiều. Vậy sự khác nhau giữa các lần chạy không phải là độ phân tán của chiếc đồng hồ. Có gì đó đã không giống nhau.
- **Kẻ khác thường:** bốn lần kia có trung bình 5,51 s và độ lệch chuẩn 0,17 s. Lần chạy 5 cách đó 4,5 lần con số này. Nhưng độ lệch chuẩn tính từ bốn lần chạy thì tự nó cũng không chắc, và chưa ai chỉ ra lỗi nào của lần chạy 5. Nó ở lại.
- **Câu của chúng tôi:** "Năm lần chạy của hỗn hợp này có chu kì trung bình 5,7 ± 0,4 s (một độ lệch chuẩn, giữa các lần chạy). Trong mười lăm phút, mỗi lần chạy thay đổi chừng một phần năm."

Bản ghi không cho ta biết *vì sao* các lần chạy khác nhau. Ấm hơn một chút, một chai cũ hơn, một cách nạp bình khác: cái nào cũng có thể. Chúng tôi đã so các con số, chứ chúng tôi không có mặt ở đó.

Còn một điều nữa không có trong bản ghi. Nó chứa một điện áp, mà không có màu, không có lượng nhiên liệu và không có cú đẩy nào. Vì vậy nó không thể cho thấy rằng dao động này là một chu trình giới hạn. Nó phù hợp với một chu trình như thế: năm lần nạp cho những dao động có độ cao và nhịp gần như nhau.
