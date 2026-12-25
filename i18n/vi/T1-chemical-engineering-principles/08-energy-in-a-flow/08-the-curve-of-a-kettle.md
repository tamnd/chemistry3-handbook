---
title: Đường cong của một ấm điện
source: content/T1-chemical-engineering-principles/08-energy-in-a-flow/08-the-curve-of-a-kettle.md
source_hash: 79df08a4
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ấm điện là một nhà máy nhỏ: một mũi tên năng lượng đi vào, một dòng hơi nước đi ra, và một phần hao hụt mà không ai ghi trên vỏ hộp. Trong bài này, bạn tìm cả ba trong một cái bảng. Bạn cần giấy, bút chì và một thứ gì đó để tính.

**Chưa có người nào làm thử.** Chúng tôi đã làm các phép tính, nhưng chưa có bạn đọc nào đi thử qua các trang này giúp chúng tôi.

## Một cái bảng bốn cột {#sec:enf-kettle-table}

**Câu hỏi.** Bao nhiêu phần điện vào được trong nước? Trước khi bắt đầu, hãy đoán: ______ phần trăm.

::: lab lab:enf-kettle (Đọc một ấm điện như người giữ sổ) {kind=data data=kettle}

Bạn chỉ đọc, vẽ và tính. Việc này mất chừng 45 phút. Không ai phải đun nước cho bài này.

Các con số là *bịa ra*. Chúng tôi đã tìm một bộ số đo thật có giấy phép mở mà không thấy. Vì thế một chương trình đã đóng vai một ấm điện chứa một kilôgam nước, và thêm vào mỗi số đo một sai số nhỏ ngẫu nhiên. Suốt thời gian ấy, nước nằm trên cân. Ấm điện thật tự tắt khi nước sôi. Cái ấm của chúng ta thì cứ đun tiếp, vì nó chỉ là một chương trình.

::: figure fig:enf-data-kettle {fig=t1-08-data-kettle width=1}
Cái ấm bịa ra. Trên cùng là nhiệt độ, ở giữa là lượng nước còn lại trên cân, dưới cùng là công suất lấy từ ổ điện.
:::

| Thời gian, s | Công suất, kW | Nhiệt độ, °C | Nước, g |
| ---: | ---: | ---: | ---: |
| 0 | 2,19 | 15,1 | 1001 |
| 30 | 2,19 | 29,0 | 1000 |
| 60 | 2,21 | 43,0 | 1000 |
| 90 | 2,22 | 56,9 | 1000 |
| 120 | 2,20 | 70,0 | 1000 |
| 150 | 2,20 | 83,8 | 1001 |
| 180 | 2,21 | 97,4 | 1000 |
| 190 | 2,21 | 99,7 | 997 |
| 240 | 2,20 | 99,8 | 951 |
| 300 | 2,21 | 100,1 | 895 |
| 360 | 2,20 | 100,2 | 839 |
| 420 | 2,19 | 100,2 | 785 |

Đây là mười hai hàng trong số 43 hàng. Cả bảng nằm trong phần dữ liệu của cuốn sách này, dưới tên `kettle`.

**Phần 1. Quãng đi lên.**

1. Hãy vẽ nhiệt độ theo thời gian. Đặt thước dọc theo những điểm đầu, rồi dọc theo những điểm cuối. Cho đến lúc sôi, đường vẽ có thẳng không?
2. Khi nào nước sôi? Hãy đọc từ hình bạn vẽ.
3. Cho đến lúc ấy, bao nhiêu kilôjun đã vào qua dây điện?
4. 1 kg nước cần bao nhiêu kilôjun để đi từ 15,1 lên 100 °C?
5. Bao nhiêu phần trăm điện đã vào được trong nước? Hãy kể hai chỗ mà phần còn lại có thể nằm ở đó.

**Phần 2. Quãng nằm ngang.**

6. Từ 190 đến 420 s, nhiệt kế không nói thêm điều gì mới. Cái cân nói gì? Mỗi giây có bao nhiêu gam bay đi?
7. Trong thời gian ấy, bao nhiêu kilôjun đã vào qua dây điện?
8. Hãy chia. *Ở đây*, một gam hơi nước tốn bao nhiêu jun? So với bảng ở @sec:enf-steam-table.
9. Bao nhiêu kilôoát đi vào không khí mà không vào hơi nước?

**Phần 3. Hai cuốn sổ gộp lại.**

10. Chính cái ấm cũng phải nóng lên. Phần hao vào không khí ở 100 °C thì bạn đã biết từ câu 9. Trên quãng đi lên, tính trung bình nó chỉ bằng một nửa. Bây giờ hãy tìm xem cái ấm đã nhận bao nhiêu.
11. Trong ba bên, bên nào được nhiều nhất: nước, cái ấm hay không khí?

:::

## Chúng tôi được những gì

**Phần 1.** Đường vẽ gần thẳng, nhưng hơi cong: 13,9 K trong 30 giây đầu, và 13,6 K từ 150 đến 180 s. Ấm càng nóng thì càng hao nhiều. Nước sôi sau chừng 187 s. Cho đến lúc ấy, $2{,}20 \times 187 = 411$ kJ đã vào qua dây điện. Nước cần $4{,}19 \times 84{,}9 = 356$ kJ. Như vậy là từ 86 đến 87 phần trăm. Phần còn lại đã làm nóng chính cái ấm, và không khí.

**Phần 2.** $997 - 785 = 212$ g bay đi trong 230 s, vậy mỗi giây 0,92 g. Qua dây điện có $2{,}20 \times 230 = 506$ kJ. Như thế là 2390 J cho một gam. Bảng ghi 2257 J. Vậy phần chênh, 130 J cho mỗi gam, đã đi vào không khí. Mỗi giây là $0{,}92 \times 130 = 120$ J, hay 0,12 kW.

**Phần 3.** Trên quãng đi lên, không khí nhận chừng 0,06 kW trong 187 s, tức là 11 kJ. Vậy còn lại $411 - 356 - 11 = 44$ kJ cho chính cái ấm. Nước được nhiều hơn hẳn, sau đó đến cái ấm, và không khí được ít nhất.

Kết quả này tốt đến đâu? Chương trình làm ra cái bảng biết sự thật. Trong đó, phần hao ở 100 °C là 0,12 kW, và cái ấm nhận 0,50 kJ cho mỗi kelvin, vậy là 42,5 kJ cho 85 K. Chúng tôi tìm được 44. Với mười hai hàng và một cây thước thì như thế không tệ.

*Những gam nước bị bỏ quên từ đâu ra?* Một cái ấm sôi thêm một phút không cần thiết sẽ đưa 55 g hơi nước vào bếp, kéo theo 132 kJ từ ổ điện. Với chừng ấy, bạn đã có thể đun một phần ba kilôgam nước cho cốc tiếp theo. Cái ấm rẻ nhất là cái ấm chỉ chứa đúng lượng nước bạn cần.
