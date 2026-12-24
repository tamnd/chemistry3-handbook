---
title: Trạng thái dừng và phần tích lại
source: content/T1-chemical-engineering-principles/03-the-balance/02-steady-and-stored.md
source_hash: 8684f1c2
translator: agent:vi-2026-12
reviewed_by: ""
---

Buổi sáng, hãy đứng trên cầu và nhìn dòng sông. Buổi tối hãy quay lại. Con sông trông vẫn thế: vẫn rộng chừng ấy, vẫn tảng đá ấy ở giữa dòng, chìm một nửa dưới nước. Vậy mà không còn giọt nước nào của buổi sáng ở đó nữa.

::: figure fig:mbl-steady-river {fig=t1-03-steady-river width=1}
Cùng một khúc sông vào buổi sáng và buổi tối. Mực nước vẫn thế, còn nước thì là nước mới.
:::

@fig:mbl-steady-river chứa ý tưởng đỡ tốn công nhất trong cả tập sách này. Nếu lượng chứa trong hộp không đổi, số hạng *tích lại* bằng không. Khi đó câu của chúng ta ngắn hơn: *vào bao nhiêu thì ra bấy nhiêu*.

## Từ "dừng" {#sec:mbl-steady}

::: definition def:mbl-steady-state (Trạng thái dừng) {lean="none: định nghĩa một từ, không có gì để chứng minh"}
Một cái hộp ở **trạng thái dừng** khi không con số nào bên trong thay đổi theo thời gian: khối lượng không đổi, thành phần không đổi, nhiệt độ cũng không đổi. Khi đó không chất nào tích lại, và
$$ \text{vào} + \text{tạo ra} = \text{ra} + \text{tiêu hao} . $$ {#eq:mbl-steady}
:::

Phần lớn nhà máy lớn chạy ở trạng thái dừng hàng tuần liền. Người ta khởi động nhà máy, rồi mất hàng giờ hay hàng ngày các con số mới đứng yên. Sau đó chúng giữ nguyên suốt ngày đêm, vì mỗi lần khởi động đều tốn thời gian và làm hỏng sản phẩm. Vì thế hầu hết sơ đồ công nghệ trong sách này có lưu lượng mà không có đồng hồ.

Trạng thái dừng *không* có nghĩa là chẳng có gì xảy ra. Sông vẫn chảy. Nồi cô đặc vẫn sôi. Mỗi phút nước mía mới lại vào và si-rô lại ra. Chỉ có hình ảnh là không đổi.

::: figure fig:mbl-steady-or-at-rest {fig=t1-03-steady-or-at-rest width=1}
Bốn cái bồn rửa. Ở hai trong số đó mực nước không đổi. Trong hai cái ấy, cái nào ở trạng thái dừng và có dòng chảy, cái nào thật sự nằm yên?
:::

Ở @fig:mbl-steady-or-at-rest, hai bồn đầu tiên có mực nước như nhau suốt cả ngày. Ở bồn thứ nhất, vòi mở và lỗ thoát cũng mở, hai bên có cùng một lưu lượng. Ở bồn thứ hai, cả vòi và lỗ thoát đều đóng. Một tấm ảnh không phân biệt được chúng. Bạn phải nhìn các mũi tên, đừng nhìn mực nước.

## Khi lượng chứa thay đổi {#sec:mbl-store}

::: definition def:mbl-accumulation (Sự tích luỹ) {lean="none: định nghĩa một tốc độ, không có gì để chứng minh"}
**Sự tích luỹ** là lượng tích lại trong mỗi đơn vị thời gian. Với một lượng chứa $m$ có một dòng vào và một dòng ra, không có phản ứng,
$$ \text{sự tích luỹ} = \dot m_\mathrm{in} - \dot m_\mathrm{out} . $$ {#eq:mbl-accumulation}
Ở đây $\dot m_\mathrm{in}$ là lưu lượng vào và $\dot m_\mathrm{out}$ là lưu lượng ra. Nếu sự tích luỹ dương thì lượng chứa tăng. Nếu nó âm thì lượng chứa giảm.
:::

Hãy lấy tháp nước của một thị trấn nhỏ. Ngày cũng như đêm, máy bơm đưa lên tháp 50 m³ nước mỗi giờ. Ban đêm thị trấn lấy 20 m³ mỗi giờ, còn khi mọi người thức dậy thì lấy 100 m³ mỗi giờ. Các con số là của chúng tôi, nhưng thị trấn nào cũng có một đường cong như thế.

::: figure fig:mbl-store-in-a-day {fig=t1-03-store-in-a-day width=1}
Trên: nước vào tháp và nước ra khỏi tháp, theo từng giờ. Dưới: lượng nước trong tháp. Ở đâu thị trấn lấy nhiều hơn máy bơm đưa lên thì lượng chứa giảm.
:::

Hãy đọc @fig:mbl-store-in-a-day từ trên xuống dưới. Lúc nửa đêm tháp có 200 m³. Cho đến sáu giờ, mỗi giờ tháp tích lại $50 - 20 = 30$ m³, nên lúc sáu giờ nó có $200 + 6 \times 30 = 380$ m³. Rồi thị trấn thức dậy. Từ sáu đến chín giờ, sự tích luỹ là $50 - 100 = -50$ m³ mỗi giờ. Sau ba giờ mất 150 m³, còn lại 230 m³.

Hãy nhìn điểm cao nhất của đường cong bên dưới. Nó không nằm ở giờ có nhiều nước vào nhất. Nó nằm ở chỗ hai đường bên trên *cắt nhau*: trước đó vào nhiều hơn ra, sau đó vào ít hơn ra. Lượng chứa lên đến đỉnh ở chỗ sự tích luỹ bằng không. Biết điều này, bạn đọc được nhiều đường cong trong khoa học mà không cần công thức.

Bây giờ hãy nhìn hai đầu của đường cong. Đến nửa đêm tháp lại có 200 m³. Vậy tính cho *cả một ngày* thì không có gì tích lại, và vào bao nhiêu thì ra bấy nhiêu: 24 lần 50 là 1200 m³, và thị trấn đã dùng 1200 m³. Từ giờ này sang giờ khác, tháp không ở trạng thái dừng. Nhưng tính cả ngày thì phép cân bằng của nó khớp như thể nó ở trạng thái dừng. Khi chọn khoảng thời gian cho một phép cân bằng, hãy chọn khoảng bắt đầu và kết thúc với cùng một lượng chứa.

## Dừng với từng chất {#sec:mbl-steady-each}

Một con số đứng yên thì chưa đủ. Hãy nghĩ đến một bể cá. Nước bay vào không khí, và mỗi tuần một lần có người đổ thêm nước máy cho đến đúng vạch cũ. Từ tuần này sang tuần khác mực nước không đổi. Thế cái bể có ở trạng thái dừng không?

Hãy xem các muối. Trong nước máy có một ít muối, và mỗi tuần lại vào thêm một ít. Nước bay đi, còn muối thì không bay được. Chúng có mũi tên vào mà không có mũi tên ra. Vì thế muối trong bể tăng dần từng tuần, sau một mực nước chẳng bao giờ nhúc nhích. Người nuôi cá biết điều này. Họ múc bớt nước cũ ra, và thế là có được mũi tên còn thiếu.

Câu chuyện này sẽ trở lại ở Chương 5 dưới một cái tên khác, và ở đó nó quyết định một nhà máy có chạy được hay không.

::: figure fig:mbl-check-steady {fig=t1-03-check-steady width=1}
Câu hỏi tự kiểm tra. Lượng chứa của bốn bồn trong một ngày. Với bồn nào thì phần *tích lại* của cả ngày bằng không? Bồn nào ở trạng thái dừng?
:::

::: check chk:mbl-steady
1. Trả lời hai câu hỏi của @fig:mbl-check-steady.
2. Hãy xét tháp nước lúc 20 giờ. Mỗi giờ nó nhận 50 m³ và cho ra 90 m³. Sự tích luỹ là bao nhiêu, và trong nửa giờ tích lại bao nhiêu?
3. Suốt buổi chiều trong một cửa hàng luôn có 40 khách. Cửa hàng nằm yên hay ở trạng thái dừng? Muốn biết, bạn sẽ đếm cái gì?
4. Một bồn tắm được xả nước vào khi lỗ thoát mở một nửa, và mực nước dâng lên. Về sau nó thôi dâng, dù không ai đụng đến vòi. Hai thứ gì đã trở nên bằng nhau?
:::
