---
title: Chưng cất
source: content/T2-transport-phenomena-and-unit-operations/09-distillation/index.md
source_hash: 211bcdaa
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:dst-opening-tower {fig=t2-09-opening-tower width=1}
Bên trái là các tháp của một nhà máy thật, có thang, sàn đứng và cửa tròn. Bên phải là hình chúng tôi vẽ một cái tháp có mười lăm cửa, với một người đứng bên cạnh. Các kích thước là số tròn, không phải bản thiết kế của một nhà máy thật.
:::

Bên đường có một cái tháp thép. Nó cao bằng ngôi nhà tám tầng, mà mảnh đến mức hai người ôm là hết vòng. Bên ngoài có thang leo lên. Và có mười lăm cái cửa tròn, cái này ở trên cái kia, cửa nào cũng đóng bằng một vòng bu lông (@fig:dst-opening-tower).

Khi tháp đã nguội và bên trong không còn gì ngoài không khí sạch, một người được huấn luyện có thể chui qua cửa ấy. Nhưng vì sao lại có người muốn vào ở mười lăm độ cao khác nhau? Sau mỗi cánh cửa có gì?

Ở đó có một thứ phải được xem, được làm sạch, và đôi khi phải thay. Và nó có mặt hết lần này đến lần khác, suốt từ dưới lên trên.

::: figure fig:dst-three-views-tray {fig=t2-09-three-views-tray width=1}
Cùng một thứ dưới ba góc nhìn: một tầng trong tháp, một cái bọt trong chất lỏng cùng các phân tử của nó, và một góc trên giản đồ.
:::

Sau mỗi cánh cửa là một cái sàn có lỗ. Chất lỏng chảy ngang trên sàn, còn hơi sủi lên qua các lỗ (@fig:dst-three-views-tray). Bạn đã biết cái sàn này từ Chương 8. Ở đó nó là một cái hộp trên giấy, và chúng ta gọi nó là một bậc. Bây giờ nó có nguyên liệu, có lửa ở dưới, có đỉnh lạnh, và có cả giá tiền.

::: figure fig:dst-look-here-first {fig=t2-09-look-here-first width=1}
Hãy nhìn vào đây trước. Ba dòng đi qua biên của tháp: nguyên liệu, sản phẩm đỉnh và sản phẩm đáy. Còn hai dòng nữa chạy vòng, một ở đỉnh và một ở đáy.
:::

Chương này thiết kế một cái tháp như thế bằng bút chì và thước (@fig:dst-look-here-first). Cuối chương, bạn tự làm lấy, trên một trang giấy.

## Mục tiêu

Học xong chương này, bạn có thể:

- gọi tên các phần của một cái tháp, và nói chỗ nào nóng, chỗ nào lạnh;
- vẽ cả hai đường làm việc cho một nguyên liệu, và đếm các bước;
- tìm số bậc ít nhất và tỉ số hồi lưu nhỏ nhất;
- tính nhiệt cho mỗi mol nguyên liệu và bề ngang của tháp;
- đổi số bậc thành số mâm;
- nói việc đun sôi phải dừng ở đâu, và kể ba đường vòng tránh chỗ ấy.

## Bạn đã sẵn sàng chưa?

1. Chất lỏng và hơi ra khỏi một bậc thì đồng ý với nhau, và $\alpha = 2{,}5$. Chất lỏng có $x = 0{,}50$. $y$ là bao nhiêu?
2. Cứ một mol đi ra ở đỉnh thì một cái tháp gửi hai mol quay về. Có bao nhiêu mol hơi đi lên?
3. Phải nhân với 2,5 bao nhiêu lần để đi từ 1 đến khoảng 100?

Đây là câu trả lời. Ở câu 1 là 0,714. Ở câu 2 là ba mol. Ở câu 3 là năm lần, vì $\ln 100/\ln 2{,}5 = 5{,}03$. Nếu hai trong ba câu bạn trả lời được ngay, hãy đi tiếp. Nếu không, hãy đọc các khung sau.

> **Đường cong.** Trên một bậc, tỉ số giữa A và B trong hơi lớn gấp $\alpha$ lần trong chất lỏng. Từ đó $y = \alpha x/(1 + (\alpha - 1)x)$ (@eq:eqs-curve).

> **Đường thẳng.** Giữa hai tầng, phép cân bằng của phần trên cho $y = \frac{R}{R+1}x + \frac{x_\mathrm{D}}{R+1}$ (@thm:eqs-operating-line). Ở đây $R$ là tỉ số hồi lưu (@def:eqs-reflux-ratio). Nó *không phải* là hằng số khí.

> **Nhiệt hoá hơi.** Biến một mol chất lỏng thành hơi thì tốn nhiệt, và khi hơi lại thành chất lỏng thì nó trả nhiệt ấy lại (@def:enf-latent-heat).

## Dự đoán

Một cái tháp cho sản phẩm 95 phần trăm. Bây giờ có người muốn 99,9 phần trăm từ cùng nguyên liệu ấy, và đầu kia cũng phải sạch như đầu này. Cái tháp phải thay đổi thế nào?

- Nó phải cao thêm 5 phần trăm.
- Nó phải cao gấp khoảng hai lần.
- Nó phải cao gấp khoảng năm mươi lần.

Hãy ghi một câu trả lời, và một câu nói vì sao. Lời giải ở @sec:dst-nines.

Chương này làm việc với benzene và toluene trên giấy. Benzene cháy được và có thể gây ung thư. Và chưng cất không phải là việc của nhà bếp: một ngọn lửa hay một cái bếp điện ở dưới một chất lỏng cháy được, trong bộ thuỷ tinh lỡ bị đóng kín, chính là cách mà nhà cửa bốc cháy. Vì thế ở đây không có bài làm ở nhà. Phòng thí nghiệm làm việc này thế nào, có giáo viên bên cạnh, là chuyện của Tập F2 (@sec:dis-never-closed).
