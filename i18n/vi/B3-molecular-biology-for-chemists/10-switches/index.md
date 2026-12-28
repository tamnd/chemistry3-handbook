---
title: Công tắc
source: content/B3-molecular-biology-for-chemists/10-switches/index.md
source_hash: 0fed5a71
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con vi khuẩn bơi trong nước nuôi có đường nho. Nó ăn, nó lớn, và nó gần như không có enzyme cắt đường sữa. Có để làm gì? Ở đây làm gì có đường sữa. Rồi đường nho hết, và ai đó cho đường sữa vào. Vài phút sau, tế bào đầy enzyme ấy. Khi công tắc mở hết cỡ, gen được đọc nhiều hơn khoảng một nghìn lần so với khi nó đóng.

Làm như vậy là hợp lí. Nhưng ai làm? Vi khuẩn không có mắt, không có lưỡi. Nó cũng không có cái đầu nào để một ý nghĩ trú ngụ. Bên trong chỉ là một túi phân tử va vào nhau, và chẳng có ai ở nhà. *Vậy ai đã nhận ra đường sữa?*

::: figure fig:swi-opening {fig=b3-10-opening-nobody-at-home width=1}
Một tế bào giữa hai loại đường. Nó cư xử như thể nó biết loại nào đang có mặt. Dấu hỏi đứng ở chỗ mà ta tìm một người biết chuyện.
:::

Câu trả lời là một loại protein duy nhất. Nó bám trên khoảng 20 chữ DNA và chắn đường. Khi một phân tử đường nhỏ gắn vào nó, nó buông ra. Toàn bộ câu chuyện chỉ có thế. Năm 1961, hai người ở Paris mô tả cái công tắc này từ các tác động của nó, khi chưa ai nhìn thấy bộ phận nào của nó. Ngày nay ta đếm được các bộ phận của nó, đặt trọng số cho các trạng thái của nó, và tính được nó làm một gen giảm đi bao nhiêu. *Bạn có thể làm việc ấy bằng một cây bút chì.*

::: figure fig:swi-three-views {fig=b3-10-three-views-switch width=1}
Công tắc trong ba cách nhìn. Mắt thấy hai cái cốc. Một chất màu do enzyme giải phóng làm một cốc có màu vàng. Phân tử là một protein có hai bàn tay đặt trên DNA. Trên giấy, nó là một tỉ lệ: chỗ ấy trống trong bao nhiêu phần thời gian?
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- vẽ các trạng thái của một công tắc và cho mỗi trạng thái một trọng số;
- tính xem một gen trống để được đọc trong bao nhiêu phần thời gian;
- nói vì sao tế bào có 10 phân tử của một protein khác với tế bào có 100;
- đoán trước điều gì thay đổi khi protein, chỗ của nó trên DNA hoặc loại đường thay đổi;
- nói một mô hình với bốn con số giải thích được gì, và nó bỏ ra ngoài điều gì.

## Bạn đã sẵn sàng chưa?

1. Một protein giữ một phân tử nhỏ với $K = \qty{2}{\micro mol/L}$. Phân tử nhỏ có nồng độ $\qty{6}{\micro mol/L}$. Bao nhiêu phần của protein đã đầy?
2. Hai trạng thái chênh nhau $3RT$ về năng lượng. Trạng thái thấp hơn xuất hiện nhiều gấp bao nhiêu lần?
3. *Vùng khởi động* nghĩa là gì?

Câu trả lời như sau. Ở câu 1, đó là $6/(2 + 6) = 75$ phần trăm (@sec:hbn-half-full). Ở câu 2, đó là $\mathrm{e}^3 = 20$ lần. Đây là thừa số Boltzmann (@sec:bol-to-e), và ở đây ta dùng nó với năng lượng của một mol, tính theo đơn vị $RT$. Ở câu 3: vùng khởi động là đoạn DNA phía trước một gen, nơi RNA polymerase bám vào để bắt đầu bản chép của nó. Chương 6 nói về vùng này.

## Dự đoán

Một tế bào có *một* phân tử của loại protein chặn gen. Trên DNA có một chỗ dành cho nó. Nó gắn vào đó với hằng số phân li 1 nmol/L, tức là khá chặt. Chỗ ấy bị chiếm trong bao nhiêu phần thời gian: 1, 20, 60 hay 99 phần trăm?

Hãy viết ra dự đoán của bạn kèm một lí do. Câu trả lời nằm ở @ex:swi-one-molecule, và bạn chỉ cần một dòng tính.
