---
title: Những chất khí không nghe lời
source: content/P3-chemical-thermodynamics/08-gases-that-do-not-behave/index.md
source_hash: bebaeb4c
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:fug-opening {fig=p3-08-opening-andrews width=1}
Phần chính của bộ dụng cụ của Andrews, vẽ theo lời mô tả của ông và không theo tỉ lệ. Cái vít đi vào nước, nước ép lên thuỷ ngân, và thuỷ ngân đẩy chất khí lên một ống thuỷ tinh có lòng ống rộng 0,2 mm. Một ống thứ hai chứa không khí dùng làm áp kế.
:::

Belfast, năm 1869. Thomas Andrews đang vặn một cái vít bằng thép. Trước mặt ông là một ống thuỷ tinh, trong ống có một cột carbon dioxide mảnh như sợi chỉ, và quanh ống là nước chảy ở 13 °C. Ông vặn, cột khí ngắn lại, áp suất tăng lên. Chất khí nào cũng làm thế.

Đến 49 atmôtphe thì có chuyện lạ. Ông vẫn vặn, cột khí vẫn ngắn đi, nhưng áp suất gần như đứng yên. Khi cột khí còn chưa đến một phần năm chiều dài của nó, áp suất lại tăng, và lần này tăng rất dốc. Trong ống bây giờ là một chất lỏng trong suốt. @fig:fug-three-views vẽ lúc ở giữa chừng.

::: figure fig:fug-three-views {fig=p3-08-three-views-crowd width=1}
Ba góc nhìn vào ống ở 13 °C, giữa chừng. Bạn thấy một mặt phân cách. Các phân tử chia thành hai đám đông, một đám thưa và một đám dày. Các kí hiệu nói rằng không đám nào thấp hơn đám nào: hai thế hoá học bằng nhau.
:::

Rồi ông làm lại tất cả với nước ở 48 °C. Lần này áp suất tăng từ đầu đến cuối. Ông đi quá 100 atmôtphe, cho đến khi một cái ống vỡ. Không có chỗ dừng, không có mặt phân cách, và không có chất lỏng nào để ai đó chỉ tay vào [@andrews1869]. (Đây là việc của phòng thí nghiệm. Thuỷ tinh chịu áp suất như vậy có thể vỡ bất cứ lúc nào, và hơi thuỷ ngân thì độc.)

Vậy chất lỏng đi đâu mất? Vẫn chất khí ấy, vẫn cái ống ấy, và các phân tử bị ép sát vào nhau như lần trước. Nếu một chất khí hoá lỏng vì bị ép, sao ở đây lại không?

Bạn sẽ thấy câu hỏi này không chỉ là chuyện một chất khí trong một cái ống. Định luật $pV = nRT$ sai ở đúng chỗ ấy, và cùng với nó, mọi công thức của $\mu$ và của $K$ có chứa áp suất cũng sai theo. Một nhà máy làm ammonia ở 200 bar không thể chấp nhận điều đó. Đến cuối chương, bạn sẽ sửa được.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc bản đồ của một chất: khí, lỏng, cả hai cùng lúc, và điểm mà ranh giới chấm dứt;
- lấy áp suất sôi ra từ một phương trình trạng thái, nhờ hai diện tích bằng nhau;
- nói xem hệ số virial thứ hai $B$ cho biết gì về hai phân tử gặp nhau;
- tính hoạt áp của một chất khí, tức là áp suất đáng ra phải đặt vào $\mu$;
- làm như vậy cho một chất khí ở giữa một đám đông các chất khí khác.

## Bạn đã sẵn sàng chưa?

Từ tập P1, bạn cần phương trình van der Waals (@eq:gas-van-der-waals) và con số $pV_\mathrm{m}/(RT)$, cho biết một chất khí chiếm bao nhiêu chỗ so với khí lí tưởng (@sec:real-gases). Từ hai chương trước, bạn cần $\mathrm{d}\mu = V_\mathrm{m}\,\mathrm{d}p$ ở nhiệt độ không đổi, và $\mu = \mu^\circ + RT\ln(p/p^\circ)$ cho khí lí tưởng.

1. Ở một áp suất nào đó, một chất khí có $pV_\mathrm{m}/(RT) = 0{,}8$. Nó chiếm nhiều chỗ hơn hay ít chỗ hơn khí lí tưởng?
2. $RT$ ở 298,15 K bằng bao nhiêu, tính bằng L bar/mol? Lấy $R = 0{,}083145$ L bar/(mol K).
3. Bạn tăng gấp đôi áp suất của một khí lí tưởng ở 298 K. $\mu$ tăng bao nhiêu?
4. Trong hai hằng số của van der Waals, hằng số nào liên quan đến lực hút giữa các phân tử?

Các câu trả lời là: ít hơn; 24,79; $RT\ln 2 = 1{,}72$ kJ/mol; $a$.

## Dự đoán

Lấy một mol nitơ ở 450 °C và ép đến 300 bar. Nó cần *nhiều* chỗ hơn phần mà định luật khí lí tưởng cho nó, *ít* chỗ hơn, hay bằng đúng phần ấy? Hãy nghĩ đến cái ống của Andrews, viết ra lựa chọn của bạn và một lí do. Câu trả lời ở @sec:fug-hot-gases.
