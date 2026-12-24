---
title: Vì sao ấm thì nhanh?
source: content/P4-chemical-kinetics/05-why-warm-is-fast/index.md
source_hash: 44bd33c0
translator: agent:vi-2026-12
reviewed_by: ""
---

Hai que phát sáng lấy từ cùng một gói. Hai người bẻ cong chúng vào cùng một lúc, và cả hai que sáng lên màu xanh lục. Một que cho vào cốc nước đá, que kia vào cốc nước ấm. Rồi có người tắt đèn.

::: figure fig:war-opening {fig=p4-05-opening-two-glow-sticks width=1}
Vẫn hai que ấy, vài phút sau và tối hôm sau. Que ấm đã sáng rực, và bây giờ nó tối. Que lạnh đã mờ, và nó vẫn còn sáng. Hình vẽ kể lại điều chúng tôi nói ở đây, không phải một phép đo.
:::

Sau năm phút, que ấm sáng đến mức bạn đọc được sách nhờ nó. Que lạnh chỉ có một ánh sáng mệt mỏi. Tối hôm sau, que ấm đã tắt, còn que lạnh vẫn sáng.

Trong que phát sáng không có đèn. Khi que cong đi, một ống thuỷ tinh mỏng bên trong vỡ ra, và hai chất lỏng chảy vào nhau. Một chất màu nhận năng lượng từ phản ứng của chúng rồi phát ra thành ánh sáng [@poisoncontrolglow2026]. Vậy độ sáng đi theo một *tốc độ*, và ở đây bạn thấy hai tốc độ cạnh nhau. Que ấm không tạo ra nhiều ánh sáng hơn que lạnh. Nó tiêu phần ánh sáng của mình nhanh hơn. (Không ai mở, cắt hay đun nóng que phát sáng. @sec:war-glow-leak nói phải làm gì khi một que bị rò.)

Ấm thì nhanh hơn bao nhiêu? Bạn đã có một công cụ cho câu hỏi này. Ở P2 bạn vẽ $\ln k$ theo $1/T$ cho các hằng số của năm 1921, bạn được một đường thẳng, và độ dốc của nó cho 53 kJ/mol với một phản ứng và 103 với một phản ứng khác (@sec:the-line-of-arrhenius). Đó là cái nhìn đầu tiên. Trong chương này bạn hỏi đường thẳng ấy những câu khó hơn. Vì sao một phản ứng ấm lại nhanh hơn *nhiều* đến thế, khi các phân tử của nó hầu như không nhanh hơn? Bạn chắc được đến đâu về một độ dốc lấy từ năm điểm? Độ dốc đo cái gì? Và chuyện gì đang xảy ra khi đường thẳng cong đi?

::: figure fig:war-three-views {fig=p4-05-three-views-warm width=1}
Ấm và lạnh với ba cách nhìn. Thứ bạn thấy là một que sáng và một que mờ. Giữa các phân tử, chỉ có vài phân tử mang nhiều năng lượng, và khi ấm thì chúng đông hơn. Trong công thức, cũng chuyện ấy là một hiệu nhỏ của $1/T$, nhân với một số lớn.
:::

## Mục tiêu

Sau chương này bạn có thể:

- nói vì sao tốc độ của các phân tử không giải thích được một phản ứng ấm, và điều gì giải thích được;
- biết khi nào câu "thêm mười độ, nhanh gấp đôi" là đúng, và khi nào nó sai xa;
- dự báo một hằng số tốc độ ở nhiệt độ mới, kèm theo độ không đảm bảo đo của nó;
- nói năng lượng hoạt hoá là gì, dưới dạng hiệu của hai năng lượng trung bình;
- nhìn một đường bị cong, gọi tên những nguyên nhân khớp với nó và những nguyên nhân không khớp.

## Bạn đã sẵn sàng chưa?

1. Một hằng số tốc độ là $\qty{2.0e-4}{s^{-1}}$ ở 20 °C và $\qty{8.0e-4}{s^{-1}}$ ở 40 °C. Năng lượng hoạt hoá gần với 30, 60 hay 100 kJ/mol hơn?
2. Một đường thẳng đi qua năm điểm có độ phân tán. Đường ấy chắc chắn nhất ở đâu: ở đầu bên trái, ở giữa, hay ở đầu bên phải?
3. Trong một chất khí ở 25 °C, vào khoảng phần nào của các lần gặp có ít nhất 50 kJ/mol: một phần trăm, một phần triệu, hay một phần tỉ?

Đây là câu trả lời. Ở câu 1, nó gần với 60 hơn. Với @eq:fas-arrhenius-two-point ở P2 bạn được 53 kJ/mol. Ở câu 2, đó là ở giữa (F3, Chương 9, @der:fit-constant-error). Ở câu 3, đó là một phần tỉ, hay đúng hơn là gần hai phần tỉ, vì $\mathrm{e}^{-50\,000/(8{,}314 \times 298)}$ bằng $1{,}7 \times 10^{-9}$ (@der:fas-fraction-above). Nếu câu 1 khó với bạn, trước hết hãy đọc @sec:the-line-of-arrhenius ở P2. Chương này bắt đầu từ chỗ mục ấy dừng lại.

## Dự đoán

Một ít sữa để trong bếp ở 25 °C, và một ít sữa khác để trong tủ lạnh ở 5 °C. Phần thứ nhất chua nhanh hơn khoảng bao nhiêu lần: hai lần, bốn lần, hay mười lần? Hãy viết ra một trong ba số. Rồi viết ra bạn cần *con số* nào để nói cho đúng hơn. @sec:ten-degrees có câu trả lời đầu tiên, và @sec:lines-that-bend có một điều bất ngờ.
