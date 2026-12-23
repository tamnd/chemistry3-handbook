---
title: Phương trình tốc độ
source: content/F1-mathematics-for-chemists/07-rate-equations/index.md
source_hash: 210ebeae
translator: agent:vi-2026-12
reviewed_by: ""
---

::: figure fig:req-generator {fig=f1-07-generator width=1}
Một máy phát technetium, cắt mở ra. Molybdenum bám vào các hạt của cột. Khi nước muối chảy qua, technetium đi theo nước vào cái lọ rỗng. Hình phác hoạ, không theo tỉ lệ, vẽ theo lời mô tả trong [@dailymed2026b].
:::

Tám giờ sáng, dược sĩ của một bệnh viện rửa một cái cột nhỏ bằng nước muối. Cột nằm trong một cái bình chì nặng, như trong @fig:req-generator, vì nó chứa molybdenum-99, một chất phóng xạ. Molybdenum ở nguyên chỗ cũ. Thứ theo nước đi ra là technetium-99m, lúc nào cũng đang sinh ra từ molybdenum. Bệnh viện cần nó cho các ca chụp hình trong ngày. Mỗi ngày rửa một lần, luôn vào cùng một giờ, là hợp với loại cột này. Một bản hướng dẫn dành cho người làm nghề nói như vậy [@eanm2019, page 68].

Hôm nay có một ca chụp bị quên. Bây giờ là hai giờ chiều, và technetium của buổi sáng đã dùng hết. Cột đã có sáu giờ để đầy lại. Lúc này trong cột có bao nhiêu technetium, so với lượng nhiều nhất mà nó có thể có sau lần rửa này?

Bạn chỉ biết hai chu kì bán rã. Của molybdenum-99 là 65,9 giờ, và của technetium-99m là 6,0 giờ [@lnhb]. Hãy bỏ phiếu trước khi đọc tiếp:

1. Khoảng một phần tư. Sáu giờ là một phần tư ngày, và sau một ngày thì cột đầy.
2. Khoảng một nửa. Sáu giờ là một chu kì bán rã của technetium.
3. Hơn một nửa, và hơn khá nhiều.
4. Gần như không có gì. Trong sáu giờ, chỉ 6 phần trăm molybdenum đã biến đổi.

Câu trả lời nào cũng có lí do, và ba trong bốn lí do dẫn đến một con số sai. Cái khó là hai việc xảy ra cùng lúc. Technetium mới đến, và technetium đang có lại mất đi (@fig:req-two-oclock). Mất nhanh hay chậm thì tuỳ đang có bao nhiêu, mà đó lại chính là con số ta đang tìm.

::: figure fig:req-two-oclock {fig=f1-07-two-oclock width=1}
Điều mà hai chu kì bán rã nói với bạn, khi lấy lượng lúc tám giờ là 100. Sau sáu giờ, cột còn 94 phần molybdenum, và lọ còn 50 phần technetium. Cột để trống là câu hỏi, và chiều cao của nó chưa nói gì cả.
:::

Vậy ta có một quy tắc cho *độ dốc*, và ta muốn có *đường cong*. Ở Chương 4, bạn có đường cong và tìm độ dốc của nó. Ở Chương 5, bạn có độ dốc ở mỗi thời điểm và cộng lại. Ở đây, độ dốc phụ thuộc vào chính đường cong. Một phương trình như thế gọi là phương trình vi phân. Cái tên dài hơn ý tưởng. Phương trình đầu tiên, bạn sẽ giải bằng một cây thước.

Cũng hai phương trình ấy cho biết một loại thuốc vào máu rồi ra khỏi máu như thế nào, và trong bình bạn giữ lại được bao nhiêu chất trung gian trước khi nó phản ứng tiếp. Cái cột của bệnh viện là trường hợp sạch nhất mà chúng tôi biết, vì không có gì quấy rầy các hạt nhân của nó.

## Mục tiêu

Sau chương này bạn có thể:

- đọc một phương trình tốc độ như một quy tắc cho độ dốc tại mỗi điểm, và tìm giá trị dừng trước khi giải bất cứ thứ gì;
- giải từng bước một phương trình bậc một, rồi thử kết quả bằng cách thay nó trở lại;
- làm như thế với một phản ứng bậc hai, với một phản ứng đi cả hai chiều, và với một bể có dòng chảy qua;
- tìm ra ba đường cong của A → B → C, và thời điểm có nhiều B nhất;
- nói sản phẩm phải đợi bước nào trong hai bước, và một đường cong đo được không thể cho bạn biết điều gì về hai bước ấy.

## Bạn đã sẵn sàng chưa?

1. Một đường cong giảm 0,6 mol/L trong 3 phút đầu. Độ dốc trung bình của nó là bao nhiêu, kèm dấu và đơn vị?
2. Độ dốc của $c_0\,\mathrm{e}^{-kt}$ là gì? Xem ở @sec:the-rules.
3. $\int_2^6 \mathrm{d}x/x$ bằng bao nhiêu? Xem ở @sec:a-small-table.
4. Một phản ứng có phương trình tốc độ phản ứng là $r = k\,c$. Nồng độ giảm còn một nửa. Tốc độ thay đổi thế nào?
5. $\ln \frac{1}{2}$ bằng bao nhiêu, lấy hai chữ số sau dấu phẩy?

Đáp án là $-0{,}2$ mol/(L min); $-k\,c_0\,\mathrm{e}^{-kt}$; $\ln 3$; tốc độ cũng còn một nửa; $-0{,}69$.

## Dự đoán

Chất A biến thành B, và B biến thành C. Cả hai bước đều là bậc một, và bước thứ hai nhanh hơn bước thứ nhất một chút. Lúc đầu chỉ có A. Hãy lấy một tờ giấy, chép lại hai trục của @fig:req-predict-frame, rồi vẽ ba lượng chất theo thời gian. Hãy đánh dấu chỗ B cao nhất. Bạn nhớ giữ tờ giấy ấy lại. Mục 7.4 sẽ trở lại với nó.

::: figure fig:req-predict-frame {fig=f1-07-predict-frame width=1}
Một cái khung cho hình vẽ của bạn. Ba điểm xuất phát đã cho sẵn. Phần còn lại là của bạn.
:::
