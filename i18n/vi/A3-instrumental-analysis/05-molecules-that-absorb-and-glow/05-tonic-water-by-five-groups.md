---
title: "title: Nước tonic trong tay năm nhóm"
source: content/A3-instrumental-analysis/05-molecules-that-absorb-and-glow/05-tonic-water-by-five-groups.md
source_hash: abf1deab
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong nước tonic có bao nhiêu quinine? Năm nhóm, mỗi nhóm hai hoặc ba sinh viên, đã hỏi điều này, mỗi tuần một nhóm [@harcher2025]. Họ có hai loại nước. Ta gọi chúng là A và B, vì tên nhà sản xuất ở đây không quan trọng. Cả năm nhóm dùng cùng một cái máy, cùng một quy trình và cùng hai loại nước ấy. Họ có được cùng một con số không?

## Loãng đi hai mươi lăm lần {#sec:glw-tonic}

Bạn đã biết vì sao không thể cho thẳng thứ nước ấy vào cuvette (@ex:glw-too-much). Các nhóm pha loãng nó 25 lần, bằng sulfuric acid loãng (@fig:glw-twenty-five).

::: figure fig:glw-twenty-five {fig=a3-05-twenty-five-times width=1}
Từ chai nước đến cuvette. Một phần nước tonic thành 25 phần. Dải dưới mỗi bình cho thấy còn lại bao nhiêu ánh sáng dọc đường đi qua một cuvette 1 cm, do tính toán.
:::

::: example ex:glw-twenty-five (25 lần đã đủ chưa?)
Một loại nước có 65 mg/L được pha loãng 25 lần. Độ hấp thụ của nó trong cuvette 1 cm là bao nhiêu? Ánh huỳnh quang của nó hụt bao nhiêu so với đường thẳng?

*Nghĩ.* Mọi thứ đều tỉ lệ với nhau: nồng độ giảm 25 lần thì độ hấp thụ cũng vậy.

*Làm.* $65/25 = 2{,}6$ mg/L. Độ hấp thụ là $1{,}08/25 = 0{,}043$. Cuvette lấy $1 - 10^{-0{,}043} = 9{,}5$ phần trăm ánh sáng. Đường thẳng sẽ nói $2{,}303 \times 0{,}0433 = 9{,}97$ phần trăm. Vậy ánh huỳnh quang hụt 4,8 phần trăm.

*Nhìn lại.* Nó gần với mức 5 phần trăm mà ta muốn dừng. Pha loãng 100 lần thì chỉ còn hụt 1,2 phần trăm. Nhưng ánh huỳnh quang cũng sẽ yếu hơn. Pha loãng là một cuộc đổi chác: bạn trả bằng tín hiệu, và bạn mua được độ thẳng.
:::

Acid còn làm thêm hai việc. Cốc nào cũng có cùng thứ acid ấy, nên phân tử quinine nào cũng ở cùng một trạng thái. Và mọi thứ khác trong nước, dù là đường, chất màu hay chloride, cũng loãng đi 25 lần. *Pha loãng mẫu thì cũng làm yếu mọi kẻ dập tắt trong đó.*

## Một đường thẳng không thẳng {#sec:glw-bent-line}

::: experiment xp:glw-five-lines (Năm đường chuẩn)
Ánh huỳnh quang của một ít quinine có tăng theo nồng độ không? Mỗi nhóm trong năm nhóm pha năm dung dịch chuẩn, từ 0,2 đến 5,0 mg/L, và đọc ánh huỳnh quang ở 450 nm khi ánh sáng 350 nm đi vào [@harcher2025]. Họ đặt một đường thẳng qua các điểm. Đường nào trông cũng tốt, với $R^2$ trên 0,99, đúng như @law:glw-little nói. Nhưng ở đầu cao, họ thấy "một độ lệch nhẹ".
:::

Các nhóm nghĩ đến sai sót khi pha dung dịch chuẩn, hoặc đến cái máy.

Còn một nghi phạm thứ ba, và bạn biết nó. *Đây là kết luận của riêng chúng tôi, không phải của bài báo.* Một dung dịch chuẩn 5 mg/L có độ hấp thụ 0,083. Theo @eq:glw-full, ánh huỳnh quang của nó hụt 9 phần trăm, dù chẳng ai làm sai điều gì. @fig:glw-standards vẽ sáu dung dịch chuẩn mà máy tính làm ra không có một sai số nào.

::: figure fig:glw-standards {fig=a3-05-curve-of-standards width=1}
Sáu dung dịch chuẩn không có sai số nào, tính cho một cuvette 1 cm mà đầu dò nhìn thấy trọn vẹn. Một mô hình. Hình trên: các điểm và đường thẳng khớp nhất. Hình dưới: phần còn lại khi bỏ đường thẳng đi. Hình vòm cho thấy chỗ cong.
:::

Đường thẳng ấy có $R^2 = 0{,}9992$, và nó sai. Bạn đã biết cái bẫy này từ F3 (@sec:fit-perfect-line). Hãy nhìn phần còn lại: trừ, cộng, cộng, cộng, cộng, trừ. Những điểm có sai số ngẫu nhiên không đứng thành hình vòm (@sec:cal-shape-and-cause).

Sai nặng đến đâu? Với một mẫu 2,6 mg/L, đường thẳng nói 2,66, tức quá 2 phần trăm. Chẳng hại gì mấy. Với một mẫu 0,1 mg/L, nó nói 0,045, chưa được một nửa. Một đường cong bị coi là thẳng gây hại nhiều nhất ở đầu nhỏ, đúng chỗ không ai nhìn trên hình.

Có ba lối ra:

1. **Dừng sớm hơn.** Đến 1 mg/L, đường thẳng hụt chưa đến 2 phần trăm, và mẫu nào quá đậm thì pha loãng thêm một lần.
2. **Khớp cả chỗ cong.** Đường cong $F = b_0 + b_1 c + b_2 c^2$ khớp với sáu điểm của chúng tôi trong phạm vi 0,02 phần trăm của điểm cao nhất. Nó cần nhiều dung dịch chuẩn hơn, và chỉ dùng được ở khoảng giữa chúng.
3. **Tính ra.** Đo cả độ hấp thụ, rồi sửa ánh huỳnh quang bằng @eq:glw-full. Cách này chỉ đúng khi đầu dò nhìn thấy cả cuvette.

Cách thứ nhất là thói quen tốt nhất. Nó tốn thêm một cái pipette.

## Con đường thêm chuẩn {#sec:glw-additions}

Một kẻ dập tắt sẽ không lộ ra trong các dung dịch chuẩn, vì chúng được pha bằng acid sạch. Vì thế bài báo còn dùng phương pháp thêm chuẩn, cho loại nước A. Ba cốc trở lên có cùng một lượng nước tonic và ngày càng nhiều quinine. Đường thẳng được đọc ngược về phía trục (@law:cal-additions-meet-the-axis).

::: figure fig:glw-additions {fig=a3-05-known-additions width=1}
Thêm những lượng đã biết vào một loại nước đã pha loãng 25 lần. Một mô hình có độ phân tán mô phỏng, làm sao cho kết quả cuối khớp với bài báo: 57 mg/L với độ không đảm bảo 26. Vùng tô màu là chỗ đường thẳng có thể gặp trục.
:::

Họ tìm được 57 ± 26 mg/L. Đường chuẩn trước đó cho 65 ± 4. Thế có nghĩa là có một kẻ dập tắt chăng? *Kết quả không nói như vậy.* Hai giá trị cách nhau 8, mà độ không đảm bảo là 26. Con đường thứ hai đã đặt một câu hỏi hay và nhận được một câu trả lời thì thầm. Lí do nằm trong @fig:glw-additions. Chỗ cắt trục nằm bên ngoài mọi điểm. Một đường thẳng lắc nhẹ ở bên trong thì lắc mạnh ở bên ngoài. Vậy muốn dùng phương pháp thêm chuẩn thì cần nhiều cốc, cần đo lặp, và các lượng thêm vào phải chừng bằng lượng trong mẫu hoặc gấp đôi.

## Năm con số cho một loại nước {#sec:glw-groups}

Đây là những gì năm nhóm tìm được bằng đường chuẩn của mình, tính bằng mg/L, cho thứ nước đúng như trong chai:

| Nhóm | 1 | 2 | 3 | 4 | 5 | Trung bình | Độ lệch chuẩn |
| --- | --: | --: | --: | --: | --: | --: | --: |
| A | 61,8 | 60,2 | 64,7 | 68,8 | 67,6 | 64,6 | 3,7 |
| B | 60,5 | 65,5 | 63,2 | 66,1 | 67,2 | 64,5 | 2,7 |

Table: Quinine trong hai loại nước, do năm nhóm đo [@harcher2025].

::: figure fig:glw-groups {fig=a3-05-five-groups-two-drinks width=1}
Mười kết quả. Các vạch ngắn là trung bình. Các thanh cho biết những lần đọc lặp lại ánh huỳnh quang của một nhóm phân tán bao nhiêu. Các nhóm khác nhau nhiều hơn thế hẳn.
:::

Mỗi nhóm đọc ánh huỳnh quang của mình nhiều hơn một lần. Các lần đọc ấy khớp nhau trong khoảng 1 phần trăm (@fig:glw-groups). Nhưng từ nhóm này sang nhóm khác, kết quả phân tán 4 đến 6 phần trăm. *Vậy lỗi không ở ánh sáng.* Có đọc lại một trăm lần cũng chẳng giúp được ai. Cái làm các nhóm khác nhau là những việc mỗi nhóm chỉ làm một lần: dung dịch chuẩn của họ, lần pha loãng của họ, tuần lễ của họ.

Ta có thấy được điều đó không? Hãy chia mỗi số đọc cho nồng độ của nó. Ta được ánh huỳnh quang của một mg/L, tức độ dốc của đường chuẩn riêng của nhóm:

| Nhóm | 1 | 2 | 3 | 4 | 5 |
| --- | --: | --: | --: | --: | --: |
| từ nước A | 37,5 | 36,3 | 36,3 | 34,6 | 35,1 |
| từ nước B | 37,5 | 36,2 | 36,3 | 34,7 | 35,1 |

Table: Số đọc cho một mg/L, tính từ bảng của bài báo.

Trong cùng một tuần, hai loại nước cho cùng một độ dốc, và phải như thế. Từ tuần này sang tuần khác, độ dốc thay đổi, nhiều nhất là 8 phần trăm. Đèn già đi, có người chỉnh một cái khe, một dung dịch chuẩn pha ra hơi đậm. Nếu nhóm 4 muốn đỡ tốn thời gian mà dùng đường chuẩn của nhóm 1 thì mọi kết quả của họ thấp đi 8 phần trăm. *Ánh huỳnh quang không có thang đo của riêng nó, nên mỗi ngày phải làm lấy cái thước của mình.*

Vậy loại nước nào có nhiều quinine hơn? Các trung bình nói 64,6 và 64,5. Khoan trả lời đã. Đó là câu hỏi của bài thực hành ở @sec:glw-lab-groups.

::: check chk:glw-stop
1. @fig:glw-check-stop vẽ phần còn lại sau khi đặt một đường thẳng qua tám dung dịch chuẩn. Đường thẳng này được dùng đến đâu?
2. Một nhóm tìm được 2,9 mg/L trong cuvette, sau khi pha loãng 25 lần. Trong chai có bao nhiêu?
3. Một người có máy tốt và muốn kết quả tốt hơn. Người ấy nên đọc mỗi cốc mười lần, hay làm phép pha loãng ba lần?
:::

::: figure fig:glw-check-stop {fig=a3-05-check-where-to-stop width=0.9}
Dùng cho câu hỏi thứ nhất. Một mô hình: đường thẳng được đặt qua bốn điểm đầu.
:::
