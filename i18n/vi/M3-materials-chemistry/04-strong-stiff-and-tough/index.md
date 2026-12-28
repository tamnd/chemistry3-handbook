---
title: Bền, cứng vững và dai
source: content/M3-materials-chemistry/04-strong-stiff-and-tough/index.md
source_hash: 77858802
translator: agent:vi-2026-12
reviewed_by: ""
---
::: figure fig:tou-opening-eleven-bars {fig=m3-04-opening-eleven-bars width=1}
Mười một thanh sau phép thử, và một cái bảng còn trống. Khe hở do mỗi thanh dãn ra được vẽ theo cùng một tỉ lệ. Số liệu lấy từ [@schuster2026].
:::

Tháng 10 năm 2025, một lớp sinh viên ở bang Texas đặt mười một thanh kim loại vào máy, hết thanh này đến thanh khác. Máy kéo cho đến khi thanh đứt đôi. Một máy tính ghi lại từng số đọc, rồi lớp học đưa các tệp cho tất cả mọi người [@schuster2026]. Bây giờ chúng nằm trước mặt bạn. *Thanh nào bền nhất? Và thanh nào cứng vững nhất?*

Câu thứ nhất dễ. Bạn tìm tải lớn nhất, chia cho tiết diện của thanh, và thấy một thanh thép. Hạng nhì thuộc về thanh kia của cùng loại thép ấy, và hai thanh khớp nhau trong vòng bảy phần trăm.

Câu thứ hai trông cũng dễ như thế, và rắc rối bắt đầu ở đây. Thanh cứng vững nhất trong các tệp cũng là thép. Nhưng thanh sinh đôi với nó, cùng kim loại, cùng lớp học, lại cho kết quả gần với đồng thau hơn là gần với thanh thắng cuộc. Một trong hai con số ấy phải sai. Thật ra gần như con số nào cũng sai, mà không ai làm ẩu cả. Trong chương này, bạn sẽ tìm ra vì sao có chuyện như vậy.

::: figure fig:tou-three-views-bar {fig=m3-04-three-views-a-bar width=1}
Một thanh, ba cách nhìn. Tay ta thấy nó dài ra. Các nguyên tử xa nhau thêm khoảng một phần nghìn. Phương trình nối hai điều ấy lại.
:::

Còn một câu chuyện thứ hai, lạ hơn. Năm 1921, kĩ sư Griffith kéo những sợi thuỷ tinh. Một chiếc que dày một milimét gãy ở một lực kéo mà thanh đồng nào của chúng ta cũng chịu được. Nhưng thuỷ tinh càng mảnh thì mỗi milimét vuông của nó càng chịu được nhiều. Một sợi mảnh hơn sợi tóc hai mươi lần giữ được gấp bảy lần thanh thép tốt nhất của lớp học [@griffith1921; @katz2000]. Vẫn là thứ thuỷ tinh ấy. *Miếng dày có thứ gì mà miếng mảnh không có?*

## Mục tiêu

Sau chương này bạn có thể:

- đổi một lực và một độ dãn thành hai con số thuộc về vật liệu chứ không thuộc về mẫu thử;
- đọc bốn con số từ đường cong của một phép thử, và nói tin được con số nào;
- đặt các từ *bền*, *cứng vững*, *dai* và *cứng* vào đúng chỗ;
- tính ứng suất bên cạnh một cái lỗ và ở đầu một vết cắt;
- tính vết nứt dài nhất mà một chi tiết còn sống chung được;
- nói cái gì chặn vết nứt trong một kim loại, một vỏ sò và một tấm kính.

## Bạn đã sẵn sàng chưa?

1. Bạn ấn cùng một lực, một lần lên đầu mũ và một lần lên đầu nhọn của một chiếc đinh ghim. Ở chỗ da chạm vào, điều gì khác nhau?
2. Một vật nặng 10 N hạ xuống 2 m. Nó cho đi bao nhiêu năng lượng?
3. Bạn bẻ một khối làm hai. Vì sao bề mặt mới tốn năng lượng?
4. Trên các trục chia theo luỹ thừa của mười, một đường thẳng đi xuống một bậc luỹ thừa trong khi $x$ tăng hai bậc. Khi $x$ lớn gấp một trăm lần thì $y$ ra sao?

Hãy so sánh. Ở câu 1, áp suất khác nhau vì diện tích khác nhau. Câu 2 là 20 J. Ở câu 3, các nguyên tử ở bề mặt mới đã mất hàng xóm. Ở câu 4, $y$ nhỏ đi mười lần. Câu nào bạn còn thấy khó thì hãy đọc ô tương ứng.

> **Lực và áp suất.** Áp suất là lực chia cho diện tích mà lực ấy tác dụng lên. Một niutơn trên một mét vuông là một pascal. Một niutơn trên một *milimét* vuông là một triệu pascal, và ta viết 1 MPa.

> **Năng lượng.** Lực nhân quãng đường, khi lực không đổi. Khi lực thay đổi, hãy chia quãng đường thành những bước nhỏ rồi cộng lại. Tổng ấy là diện tích dưới đường cong của lực.

> **Giá của một bề mặt.** Tạo ra một mét vuông bề mặt mới thì tốn năng lượng bề mặt $\gamma$ (@def:dro-surface-energy). Có nó là vì nguyên tử ở ngoài rìa có ít hàng xóm hơn (@sec:dro-inside-and-edge).

> **Luỹ thừa của mười trên cả hai trục.** Một đường thẳng có hệ số góc $n$ nghĩa là $y \propto x^n$. Hệ số góc $-\tfrac12$ nghĩa là $y$ tỉ lệ với một chia cho căn bậc hai của $x$.

## Chương này đứng ở đâu

Đây là chương của các lực. Nó nhìn vào một mẩu của một vật liệu và hỏi một lực kéo làm gì với mẩu ấy. Chương 5 lấy các con số này để chọn vật liệu. Chương 12 dùng sợi để chặn vết nứt, còn Chương 13 để một vết nứt lớn chậm rãi qua nhiều năm. Các hàng nguyên tử trong kim loại trượt đi thế nào là chuyện của Tập M8. Vì sao dây thun lại là một lò xo thì bạn đã biết từ @sec:hrd-coils-and-knots.

## Dự đoán

Hãy lấy hai dải giấy rộng bằng nhau. Ở giữa dải thứ nhất có một lỗ tròn. Ở giữa dải thứ hai có một vết cắt thẳng nằm ngang, rộng đúng bằng cái lỗ. Có người kéo hai đầu. Dải nào đứt trước?

- dải có lỗ, vì nó thiếu nhiều giấy hơn
- dải có vết cắt
- cả hai đứt ở cùng một lực, vì bề rộng giấy còn lại bằng nhau

Hãy chọn trước, và viết ra một lí do. Bạn có thể thử ngay trên bàn với @lab:tou-cut-or-hole.
