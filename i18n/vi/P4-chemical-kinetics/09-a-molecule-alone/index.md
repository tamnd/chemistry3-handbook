---
title: Một phân tử một mình
source: content/P4-chemical-kinetics/09-a-molecule-alone/index.md
source_hash: c103606e
translator: agent:vi-2026-12
reviewed_by: ""
---

"Kể cho tớ một chuyện đi," cô bạn cầm quyển sổ nói. "Một phân tử $\ce{N2O5}$ bay qua một nơi trống không. Không ai chạm vào nó. Một phút trước nó còn lành lặn. Bây giờ nó vỡ ra. Tại sao lại là *bây giờ*?"

"Tại sao lại không?" bạn của cô nói. "Một hạt nhân radium cũng làm thế. Nó nằm đó một nghìn năm, không ai chạm vào, rồi nó đi."

"Ừ, nhưng một hạt nhân không để ý trời ấm hay lạnh. Phân tử của tớ thì có. Ấm thêm mười độ, và nó đi sớm gấp bốn lần. Nếu không ai chạm vào nó, làm sao nó biết là căn phòng ấm?"

"Hay là từ các bức tường? Một bức tường ấm có phát sáng một chút."

"Có thể. Hoặc là vẫn có ai đó chạm vào nó."

"Nhưng thế thì có hai hạt tham gia, và bậc phải là hai. Chính cậu bảo tớ rằng nó là một."

"Tớ có bảo thế. Tớ đã đo mà."

Họ nhìn nhau. Cả hai đều đúng, và hai câu ấy không thể cùng đúng.

::: figure fig:alo-opening-dialogue {fig=p4-09-opening-dialogue width=1}
Hai câu hỏi về việc vỡ ra. Một hạt nhân giữ nhịp riêng của nó khi lạnh cũng như khi ấm. Một phân tử thì không.
:::

Đây không phải là một cuộc cãi nhau tự đặt ra. Vào những năm quanh 1920, một số nhà hoá học và vật lí giỏi nhất đã tranh luận với nhau đúng như thế. Chất khí trong đoạn đối thoại là ví dụ họ thích nhất. Câu trả lời đến năm 1922, trong một buổi thảo luận, và nó ngắn. Nó chỉ cần một ý nghĩ mới, và bạn có thể tự tìm ra ý nghĩ ấy ở những trang sau.

Câu trả lời ấy còn đưa ra một lời hứa. Nếu bạn lấy đi đủ nhiều khí quanh phân tử, thì bậc phải *đổi*. Vì vậy người ta hút khí ra, năm này qua năm khác, và chờ sự thay đổi. Nó có đến, nhưng quá muộn, và không ai hiểu vì sao. Phần này của câu chuyện mãi đến khoảng năm 1950 mới kết thúc, và bạn sẽ kết thúc được nó bằng một dòng đại số.

## Mục tiêu

Sau chương này bạn có thể:

- nói câu đố là gì, và thử ý nghĩ rằng thành bình ấm làm việc này bằng ánh sáng;
- dẫn ra định luật của một phân tử nhận năng lượng trong một cú va chạm và có thể lại mất nó;
- đọc một đường cong suy giảm, và tìm hai giới hạn cùng điểm giữa của nó;
- đếm xem năng lượng đi lại trong một phân tử như thế nào, và nói vì sao một phân tử lớn có thể đợi;
- nói vì sao hai nguyên tử gặp nhau cần một hạt thứ ba, và hạt này mang đi cái gì;
- nói định luật đơn giản sai ở đâu, và sai bao nhiêu.

## Bạn đã sẵn sàng chưa?

1. B được tạo ra từ A với tốc độ $r$ và rời đi theo hai cách, với các hằng số $a$ và $b$. Lượng của nó gần như không có gì. Ở trạng thái dừng, $[\mathrm{B}]$ bằng bao nhiêu?
2. Trong phòng bạn, một phân tử nitơ bị va bao nhiêu lần trong một giây? Nó bay bao lâu giữa hai cú va chạm?
3. Một mẫu radium được làm lạnh từ 20 °C xuống −200 °C. Chu kì bán huỷ của nó thay đổi thế nào?

Đây là các câu trả lời. Ở câu 1, cái gì được tạo ra thì phải rời đi: $[\mathrm{B}] = r/(a + b)$ (@def:nev-steady-state). Ở câu 2, đó là khoảng $7 \times 10^9$ lần, và nó bay trong 0,14 ns (@ex:hit-one-molecule). Ở câu 3 thì không có gì xảy ra. Sự phân rã của một hạt nhân không hỏi đến nhiệt độ (@def:dec-radioactive-decay ở S13). Nếu câu 1 khó với bạn, hãy đọc Chương 6 trước. Chương này là chị em của nó.

## Dự đoán

Một chất khí loãng $\ce{N2O5}$ ở trong bình, với áp suất nhỏ đến mức mỗi phân tử chỉ bị va một trăm nghìn lần trong một giây. Bạn thêm vào thật nhiều helium. Helium không phản ứng với gì cả. Giai đoạn đầu tiên, $\ce{N2O5 -> NO2 + NO3}$, sẽ nhanh lên, chậm đi, hay vẫn như cũ? Hãy viết ra câu trả lời của bạn và một câu nêu lí do. @sec:alo-helium trở lại với câu hỏi này.
