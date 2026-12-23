---
title: Những ý nghĩ sai về nhiệt và áp suất
source: content/P3-chemical-thermodynamics/13-heat-it-or-squeeze-it/08-wrong-about-pressure-and-heat.md
source_hash: 4a1b211d
translator: agent:vi-2026-12
reviewed_by: ""
---

Bốn câu nghe rất đúng. Hai câu đầu đã được nghiên cứu, trong những bài báo bạn đã gặp ở @sec:sqz-rule. Với câu cuối, chúng tôi đã tìm một nghiên cứu mà không thấy. Chính chúng tôi đã mắc phải nó khi lên kế hoạch cho chương này: bản kế hoạch đầu tiên nói rằng đáp số lí tưởng hơi thấp quá, mà nó đâu có thấp.

## Áp suất có làm K thay đổi không?

::: misconception mis:sqz-pressure-changes-k (Áp suất làm hằng số thay đổi)
*"Ở áp suất cao hơn có nhiều ammonia hơn, vậy $K$ lớn hơn."* Có nhiều ammonia hơn, và $K$ vẫn thế. Hai thứ này thuộc về hai nơi khác nhau. Phần ammonia $y$ thuộc về một hỗn hợp. $K$ thuộc về phản ứng ở một nhiệt độ, với mỗi khí ở 1 bar (@sec:sqz-k-stays). Trong thương số, phần ammonia cao hơn được bù lại bằng áp suất riêng phần cao hơn của nitơ và hydrogen, mà một trong hai lại có luỹ thừa bậc ba (@fig:sqz-misconception-pressure-changes-k).
:::

::: figure fig:sqz-misconception-pressure-changes-k {fig=p3-13-misconception-pressure-changes-k width=1}
Một hàng $K$ cho bốn áp suất, và một hàng phần ammonia. Chỉ hàng thứ hai thay đổi. Khí lí tưởng ở 450 °C.
:::

Có một thứ làm $K$ thay đổi thật, đó là nhiệt độ. Nếu một bảng số có một "hằng số" thay đổi theo áp suất thì đã có người tính nó bằng áp suất riêng phần cho một chất khí không lí tưởng (@sec:sqz-factor).

## Hỗn hợp có muốn gì không?

::: misconception mis:sqz-system-wants (Hỗn hợp tự vệ)
*"Bạn ấn, và hệ muốn thoát khỏi áp suất."* Chất khí không có mong muốn. Các phân tử lúc nào cũng va vào nhau theo cả hai chiều phản ứng. Sau khi ép, đối với năng lượng Gibbs, đường đến ammonia là đường xuống dốc, còn đường về là lên dốc (@sec:sqz-squeeze). Khi độ dốc lại bằng không, áp suất *không* trở về chỗ cũ. Nếu pit-tông giữ 200 atmôtphe thì nó vẫn là 200. @fig:sqz-misconception-system-wants có hình ảnh mà chúng tôi muốn đặt vào chỗ của điều mong muốn ấy.
:::

::: figure fig:sqz-misconception-system-wants {fig=p3-13-misconception-system-wants width=1}
Không có ý muốn, chỉ có độ dốc. Trước khi ép, hỗn hợp nằm ở điểm thấp nhất. Việc ép dời thung lũng đi, và hỗn hợp thấy mình đứng trên sườn dốc.
:::

Hình ảnh một hệ biết tự vệ là một mẹo nhớ. Nó hỏng ngay khi bạn hỏi *chống lại cái gì*. Argon ở thể tích không đổi làm áp kế chỉ cao hơn, và chẳng có gì tự vệ cả (@sec:sqz-argon).

## Quy tắc có luôn trả lời được không?

::: misconception mis:sqz-rule-always (Quy tắc Le Chatelier luôn cho câu trả lời)
*"Thêm nitơ vào thì được thêm ammonia."* Ở thể tích không đổi thì đúng. Ở áp suất không đổi thì tuỳ xem đã có bao nhiêu nitơ ở đó rồi (@sec:sqz-nitrogen). Quy tắc ngắn vì nó bỏ qua chuyện cái gì được giữ không đổi. Đặt điều ấy trở lại thì nó dài bằng phép tính với $Q_\mathrm{r}$, mà phép tính này thì không có ngoại lệ.
:::

## Lí thuyết tốt hơn có gần hơn không?

::: misconception mis:sqz-better-model (Mô hình tốt hơn luôn đến gần thí nghiệm hơn)
*"Khí thực cho 16,9, khí lí tưởng cho 16,2. Trong ống có 16,35. Vậy ở đây định luật khí lí tưởng là mô hình tốt hơn."* Một con số là một quan toà tồi, vì sai số có dấu, và hai sai số có thể triệt tiêu nhau. Hãy nhìn nhiều điểm ở những điều kiện khác nhau (@sec:sqz-pattern). Ở đó, mô hình tốt hơn có một độ lệch đứng yên và do một nguyên nhân. Mô hình đơn giản hơn thì đúng ở một áp suất và sai ở cả hai phía của nó.
:::

Vài thói quen giúp được cho cả bốn câu: viết ra cái gì không đổi, viết ra $Q_\mathrm{r}$, và đừng bao giờ tin một lần trúng duy nhất.
