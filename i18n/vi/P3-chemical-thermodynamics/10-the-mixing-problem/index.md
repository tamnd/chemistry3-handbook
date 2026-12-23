---
title: Rắc rối khi trộn
source: content/P3-chemical-thermodynamics/10-the-mixing-problem/index.md
source_hash: 7da3c01b
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:mix-opening {fig=p3-10-opening-cap width=1}
Cùng một cái chai trước và sau khi mở nắp. Đây là hình vẽ, không phải ảnh chụp. Chất lỏng ở bên phải chính là chất lỏng ở bên trái, một giây sau đó.
:::

Một chai nước có gas đứng trên bàn, nắp còn đóng. Hãy giơ nó trước một ngọn đèn hay một bức tường sáng, không bao giờ về phía mặt trời. Nước trong veo, không có một bọt nào, và nó có thể đứng yên như thế hàng tháng. Bây giờ cái nắp xoay. Có một tiếng xì, và ngay giây sau bọt nổi lên từ khắp nơi (@fig:mix-opening).

Không ai chạm vào nước. Không ai làm nó nóng lên, cũng không ai cho thêm gì vào. Chất lỏng sau tiếng xì vẫn là chất lỏng trước đó, với chừng ấy carbon dioxide ở trong. Vậy mà trước đó, chất khí yên phận ở trong nước hàng tháng trời, còn bây giờ nó vội vã ra đi. Thế thì lí do không nằm trong chất lỏng. Cái gì đã thay đổi?

Tiếng xì là câu trả lời ngắn gọn: một ít khí đã rời khoảng trống dưới nắp. Nhưng tại sao các phân tử ở trong nước lại phải bận tâm đến chất khí ở một chỗ khác? Và bao nhiêu khí phải ra đi thì nước mới yên trở lại? Muốn biết, bạn cần một con số cho sức đẩy của một chất ở *bên trong* một hỗn hợp, và con số ấy là chuyện của chương này.

Chương 7 đã cho bạn sức đẩy này với chất khí: đó là thế hoá học $\mu$, trong đó có logarit của áp suất. Với một hỗn hợp lỏng thì không có áp suất nào của riêng một chất để mà tra. Có một mẹo giúp được ta. Hãy để chất lỏng cân bằng với hơi của chính nó, khi ấy sức đẩy của mỗi chất ở hai bên bằng nhau. Hơi là chất khí, và ở đó bạn đọc được. Thế là một cái áp kế đo được điều mà một phân tử cảm thấy giữa đám đông những phân tử khác.

Với mẹo này, bạn sẽ gặp hai định luật đơn giản, và sẽ thấy cả hai đều có lúc sai. Rồi bạn sẽ đo xem một hỗn hợp cách mỗi định luật bao xa, bằng những con số mà một nhà hoá học ở Leipzig đã ghi lại năm 1900. Cuối chương, cũng những con số ấy cho bạn biết chất lỏng nào không chịu trộn với nhau, và hỗn hợp nào sôi như một chất duy nhất.

## Mục tiêu

Sau chương này, bạn có thể:

- tính áp suất và thành phần của hơi ở trên một hỗn hợp lí tưởng, và nói vì sao một chất lạ trong chất lỏng làm áp suất hơi của nó giảm;
- tính lượng khí tan vào nước ở một áp suất cho trước, ở 5 °C và ở 25 °C;
- viết $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln a_\mathrm{B}$ cho một dung môi, một chất tan, một chất khí và một chất rắn, và nói rõ mình đo từ đường nào;
- tìm hoạt độ và hệ số hoạt độ từ các số đo về hơi, và kiểm tra chúng mà không cần thí nghiệm thứ hai;
- nhìn đường cong của $G$ để nói hai chất lỏng có trộn với nhau không, và tìm hỗn hợp sôi cạn mà không đổi thành phần.

## Bạn đã sẵn sàng chưa?

1. Một hỗn hợp có 1 mol chloroform và 3 mol acetone. Phần mol của chloroform là bao nhiêu?
2. Một chất khí bị nén từ 1 bar lên 2 bar ở 298 K. Thế hoá học của nó tăng bao nhiêu? Công thức ở Chương 7.
3. Trong một hỗn hợp của hai chất A và B ở nhiệt độ và áp suất không đổi, thành phần thay đổi một chút và $\mu_\mathrm{A}$ giảm. Bạn nói được gì về $\mu_\mathrm{B}$?
4. Nước 25 °C ở trong một cái bình kín, phía trên chỉ có hơi của chính nó. Áp suất là 3,17 kPa. Bạn làm cho khoảng trống phía trên nước rộng gấp đôi rồi chờ. Bây giờ áp suất là bao nhiêu?

Các câu trả lời là: 0,25; $RT\ln 2 = 1{,}72$ kJ/mol; nó tăng; vẫn là 3,17 kPa, vì có thêm nước bay hơi.

Nếu câu thứ hai hoặc thứ ba làm bạn lúng túng, đây là những gì cần nhớ từ Chương 7.

- Thế hoá học $\mu_\mathrm{B}$ là giá của một mol B thêm vào: độ dốc của năng lượng Gibbs khi thêm một chút B mà mọi thứ khác giữ nguyên. Vật chất đi đến nơi có $\mu$ thấp hơn. Khi $\mu_\mathrm{B}$ ở hai nơi bằng nhau thì xét chung không có gì thay đổi.
- Với một khí lí tưởng, $\mu_\mathrm{B} = \mu_\mathrm{B}^\circ + RT\ln(p_\mathrm{B}/p^\circ)$, trong đó $p_\mathrm{B}$ là áp suất của B trong chất khí và $p^\circ$ là \const{p_std}.
- Ở nhiệt độ và áp suất không đổi, giá của hai chất ràng buộc nhau qua định luật Gibbs-Duhem: $x_\mathrm{A}\,\mathrm{d}\mu_\mathrm{A} + x_\mathrm{B}\,\mathrm{d}\mu_\mathrm{B} = 0$. Giá này giảm thì giá kia tăng.

Câu thứ tư nói về áp suất hơi của một chất lỏng (Chương 9). Nó phụ thuộc vào nhiệt độ chứ không phụ thuộc vào bình to hay nhỏ.

## Dự đoán

Ở 35 °C, chloroform có áp suất hơi 293 mmHg, còn acetone có 344. Đơn vị cũ này là chiều cao của một cột thuỷ ngân: 1 mmHg là 133,3 Pa. Bạn trộn hai chất sao cho một nửa số phân tử là chloroform và một nửa là acetone. Áp suất ở trên hỗn hợp sẽ là bao nhiêu: khoảng 319 mmHg, ở chính giữa? Cao hơn? Thấp hơn?

Chỉ làm việc này trên giấy. Chloroform là chất độc, còn hơi của acetone, chất có trong nhiều loại nước tẩy sơn móng tay, rất dễ bắt lửa. Không ai trộn chúng ở nhà.

Hãy viết ra câu trả lời và một lí do. Giá trị đo được ở @sec:mix-first-test.
