---
title: Chất rắn đổi dạng
source: content/M2-solid-state-chemistry/14-solids-that-change/index.md
source_hash: b663bc25
translator: agent:vi-2026-12
reviewed_by: ""
---

Người thợ gốm đã đợi suốt đêm. Lửa đã tắt, lò đang nguội, và chị không đợi thêm được nữa. Chị hé cửa lò rộng bằng một bàn tay. Bên trong có tiếng *ping*, mảnh và trong. Khi chị nhấc cái đĩa to nhất lên, nó có một vết nứt từ mép này sang mép kia.

Không có gì chạm vào cái đĩa. Nó lành lặn khi vào lửa, và qua lúc nóng nhất nó vẫn lành lặn. Vết nứt đến trên đường *đi xuống*, ở một nhiệt độ mà đất sét đã cứng từ lâu (@fig:flp-opening). *Chuyện gì đã xảy ra trong cái đĩa?*

::: figure fig:flp-opening {fig=m2-14-opening-crack-in-a-plate width=1}
Một cái đĩa có một vết nứt, và chỗ trên đường từ lửa đi xuống mà thợ gốm nghe thấy tiếng ấy. Đường cong là hình phác, không có số.
:::

Đất nung chứa đầy những hạt thạch anh nhỏ. Ở 573 °C, mỗi hạt ấy nhỏ đi một chút. Tất cả cùng làm thế trong khoảng vài độ, và chiều dài giảm gần nửa phần trăm. Đất sét ở giữa chúng không theo. Vậy trong một lúc, cái đĩa quá rộng so với chính các hạt của nó. Thợ gốm nói tiếng Anh gọi vết nứt này là *dunt* [@wikipediaquartzinversion2026].

Bây giờ mới đến phần lạ. Ở 573 °C, thạch anh không nóng chảy. Trước đó nó rắn, sau đó nó cũng rắn. Không liên kết nào đứt, không có gì đi vào và không có gì đi ra. Vậy mà trước là một tinh thể, sau là một tinh thể khác, với phép đối xứng khác, thể tích khác và những khả năng khác. Lần sau nóng lên, nó đổi trở lại.

::: figure fig:flp-three-views {fig=m2-14-three-views-quartz width=1}
Thạch anh nhìn từ ba phía. Với mắt: một viên đá trong. Các nguyên tử: những tứ diện oxygen có silicon bên trong, nhìn dọc theo trục chính và vẽ từ các vị trí đo được [@codkihara2026]. Trên giấy: một công thức, viết hai lần.
:::

(Thạch anh trong một viên đá thì vô hại. *Bụi* mịn của nó làm hỏng phổi vĩnh viễn [@hsesilica2024], nên không ai mài hay cắt viên đá nào cho chương này.)

Các chất rắn khác đổi theo cách khác. Trong cái lạnh, một mẩu thiếc có thể vụn thành bột sau vài tuần, và mẩu thiếc ấy không còn gì. Còn ở một loại gốm, các nhà hoá học dùng chính sự thay đổi: khi có vết nứt, các hạt ở đầu vết nứt đổi dạng, và vết nứt dừng lại.

Nhiều người học giải thích sự thay đổi của thạch anh bằng một câu nghe rất ổn: *chất rắn chảy ra một chút rồi cứng lại.* Chương này lấy câu ấy đi của bạn, và cho bạn một câu hỏi tốt hơn. Khi một chất rắn thay đổi, hãy hỏi *cái gì bị phá vỡ*.

## Mục tiêu

Sau chương này bạn có thể:

- nói ở hai dạng của một chất rắn, cái gì phải khác nhau và cái gì phải giống nhau;
- phân loại một sự thay đổi theo cái bị phá vỡ, và từ đó đoán nó nhanh đến đâu;
- đọc ra sự đổi dạng từ một thể tích và từ một giản đồ bột;
- dự đoán nhiệt và áp suất đẩy sự thay đổi về phía nào, và đẩy bao nhiêu;
- nhìn phép đối xứng mà nói tinh thể nào cho điện áp khi bị ép, và sự đổi dạng làm gì với điện áp ấy;
- tìm mặt phẳng chung của một song tinh;
- giải thích vì sao một loại gốm chặn được vết nứt.

## Bạn đã sẵn sàng chưa?

1. Một mol chất đi từ pha α sang pha β. Phương trình Clapeyron nói gì về độ dốc của biên giới giữa hai pha?
2. Một khối lập phương có vạch (200) ở một góc. Bây giờ một cạnh của ô mạng dài ra một chút, còn hai cạnh kia vẫn bằng nhau. Bạn nghĩ sẽ có mấy vạch ở chỗ ấy?
3. Một tinh thể phải có gì thì lực ép nào cũng không cho điện áp?
4. Một chất rắn nở thêm 3 phần trăm thể tích, đều theo mọi hướng. Một thanh làm bằng chất ấy dài thêm bao nhiêu?

Đây là các câu trả lời. Câu 1: $\mathrm{d}p/\mathrm{d}T = \Delta S/\Delta V$ (@eq:ice-clapeyron-s). Câu 2: hai vạch, vì các khoảng cách $a/2$ và $c/2$ không còn bằng nhau (@eq:pdr-distance). Câu 3: nó có tâm đối xứng (@prop:fbd-voltage). Câu 4: khoảng 1 phần trăm, tức một phần ba của thay đổi thể tích.

::: informal (Những gì bạn cần từ Tập P3)
Mỗi pha có một năng lượng Gibbs mol $G_\mathrm{m} = H_\mathrm{m} - TS_\mathrm{m}$. Rốt cuộc, chất đi về pha có giá trị thấp nhất. Khi ấm lên, $G_\mathrm{m}$ giảm, và pha nào có entropy lớn hơn thì giảm nhanh hơn. Khi áp suất tăng, $G_\mathrm{m}$ tăng, và pha nào có thể tích lớn hơn thì tăng nhanh hơn. Quy tắc này nói đi về đâu, và không bao giờ nói bao giờ đến.
:::

## Dự đoán

Hai chất rắn đổi dạng. Ở chất thứ nhất, sự thay đổi chạy qua một hạt trong chưa đến một micrôgiây. Ở chất thứ hai, nó mất một năm. Cả hai đều mát, khô và tinh khiết. Lí do có thể là gì?

Hãy viết ra một câu. Câu trả lời ở @sec:flp-speed.
