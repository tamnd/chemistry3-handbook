---
title: Bốn ý nghĩ sai về phần còn thiếu
source: content/Q1-quantum-chemistry/14-what-is-missing/08-wrong-about-the-rest.md
source_hash: 1096287a
translator: agent:vi-2026-12
reviewed_by: ""
---

Những con số nhỏ, những máy tính lớn và những bức ảnh nhiều màu dễ làm ta nhầm. Ở mỗi khung, hãy dừng lại sau câu hỏi và tự trả lời trước khi đọc tiếp.

::: misconception mis:mis-small-so-unimportant (Một phần trăm không phải là ít)
"Phương pháp này có 99 phần trăm của năng lượng. Phần trăm cuối cùng là để cho những người mê chữ số." Bạn nói gì?

Hãy hỏi: phần trăm của cái gì? Năng lượng toàn phần của $\ce{N2}$ là gần 3000 eV, còn liên kết là 10 eV. Nửa phần trăm còn thiếu lớn hơn cả liên kết (@sec:mis-one-percent). Điều đáng kể là sai số đặt bên cạnh *câu hỏi*, chứ không phải đặt bên cạnh tổng (@fig:mis-error-small-so-unimportant).
:::

::: figure fig:mis-error-small-so-unimportant {fig=q1-14-error-small-so-unimportant width=0.95}
Cùng một phần năng lượng còn thiếu của $\ce{N2}$ trên hai thang. Trái, bên cạnh năng lượng toàn phần: ý nghĩ sai. Phải, bên cạnh liên kết.
:::

::: misconception mis:mis-better-computer (Máy tính tốt hơn không làm cho một định thức thành chính xác)
Một người bạn có máy tính mới. "Bây giờ tôi lấy được một nghìn hàm, và kết quả sẽ chính xác." Có đúng thế không?

Có nhiều hàm hơn thì năng lượng đi xuống, rồi dừng lại ở giới hạn của phương pháp (@sec:scf-never). Với helium, giới hạn ấy cao hơn thật 1,14 eV, trên mọi máy tính của thế giới. Sai số không nằm trong phép tính. Nó nằm trong dạng của hàm sóng: một định thức không có chỗ cho "electron kia đang ở đâu vào lúc này". Muốn xuống thấp hơn, bạn cần thêm định thức chứ không cần thêm chữ số.
:::

::: misconception mis:mis-average-is-enough (Lực đẩy trung bình không làm cho các electron tránh nhau)
"Trong định thức tốt nhất, các electron đẩy nhau. Vậy chúng đã tránh đường của nhau rồi." Phần nào đúng?

Câu đầu tiên. Lực đẩy có trong phép tính, và nó làm cho đám mây của mỗi electron rộng ra. Nhưng đó là lực đẩy của một *đám mây*. Nó như nhau ở bên trái và bên phải hạt nhân, dù electron kia đang ở đâu. Ở @sec:mis-dodge, bạn đã thấy điều này với helium. Cả hai đám mây đều rộng, vậy mà các electron vẫn gặp nhau thường xuyên như hai người chẳng biết gì về nhau (@fig:mis-they-dodge). Chỉ những electron cùng spin mới tránh nhau, và chúng làm thế nhờ dấu trừ.
:::

::: misconception mis:mis-photographed (Chưa ai chụp ảnh được một orbital)
"Trên báo có ảnh của một orbital. Vậy orbital là những vật có thật trong phân tử." Trong ảnh có gì?

Có một hàm đo được, thuộc về *hai* trạng thái: phân tử trước khi một electron ra đi, và ion sau đó (@sec:mis-honest). Hàm ấy thường có dạng gần giống orbital cao nhất. Nhưng trong phân tử không có danh sách orbital nào viết sẵn. Bạn có thể xoay các orbital đã đầy vào nhau, và không có gì mà người ta đo được thay đổi (@der:mis-turn, @fig:mis-error-orbital-photographed).
:::

::: figure fig:mis-error-orbital-photographed {fig=q1-14-error-orbital-photographed width=0.95}
Bức tranh sai, đã gạch chéo: một máy ảnh trước một orbital của phân tử. Phải: hai trạng thái với một electron ở giữa.
:::

Chúng tôi không tìm thấy nghiên cứu nào về ba ý nghĩ đầu. Về ý cuối, có một nghiên cứu năm 2008 xem học sinh học được gì về các ý tưởng của hoá học lượng tử, và chúng tôi chỉ biết tên của nó [@papaphotis2008]. Cả bốn là những chỗ nhầm mà các từ và các con số của chương này dễ gây ra.
