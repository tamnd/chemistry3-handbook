---
title: Những quan niệm sai về việc rửa khí
source: content/T2-transport-phenomena-and-unit-operations/10-absorption-and-extraction/09-wrong-ideas-about-washing-gases.md
source_hash: 3c6105a4
translator: agent:vi-2026-12
reviewed_by: ""
---

Có năm quan niệm cản đường chương này. Chúng tôi đã tìm một nghiên cứu với người học về việc rửa khí, và không tìm thấy. Vì thế chúng tôi không nói được những quan niệm này phổ biến đến đâu. Chúng tôi viết chúng ra vì các con số của chương này nói ngược lại.

::: misconception mis:abx-more-is-better (Càng nhiều dung môi càng tốt)
**Quan niệm.** Nước chảy xuống càng nhiều thì khí càng sạch. Vậy cứ mở hết vòi.

**Vì sao nghe có lí.** Với một cái tháp đã có thì đúng. Thêm nước không bao giờ làm khí bẩn hơn, chừng nào tháp chưa bị sặc.

**Sai ở đâu.** Nước thì phải bơm lên, rồi phải làm rỗng lại. Từ gấp đôi lên gấp ba lượng ít nhất, cái tháp của @ex:abx-tower-height chỉ thấp đi nửa mét. Còn máy bơm và nhiệt của tháp thứ hai thì tốn thêm một nửa. Tổng của hai thứ có một điểm thấp nhất (@sec:abx-six, @fig:abx-error-more-solvent).

**Một phép thử.** Hãy tính $x_\mathrm{out}$ trong @ex:abx-wash. Nhiều nước hơn thì nó giảm. Bạn đem cùng một lượng khí ra ngoài trong nhiều nước hơn.
:::

::: figure fig:abx-error-more-solvent {fig=t2-10-error-more-solvent width=1}
Một phép rửa tốn bao nhiêu trong một năm, theo lượng nước, với những cái giá do chúng tôi bịa ra. Nhiều nước hơn thì tháp rẻ đi, còn bơm và nhiệt đắt lên. Tổng có điểm thấp nhất ở khoảng 1,6 lần lượng ít nhất.
:::

::: misconception mis:abx-gone-for-good (Phép rửa làm chất khí mất hẳn)
**Quan niệm.** Khí đi vào tháp, và khí sạch đi ra. Vậy là phần xấu đã mất.

**Vì sao nghe có lí.** Ở ống khói, người ta nhìn khí chứ không nhìn nước.

**Sai ở đâu.** Không phân tử nào mất cả. Khí mất cái gì thì nước có cái ấy (@sec:abx-balance). Khi ấy nó cần một cái tháp thứ hai, một công dụng, hoặc một chỗ để ở lại.

**Một phép thử.** Vẽ một đường quanh cả nhà máy, với cái vòng ở bên trong, rồi hỏi chất ấy rời đi qua mũi tên nào.
:::

::: misconception mis:abx-used-up (Dung môi bị dùng hết)
**Quan niệm.** Phép rửa ăn dung môi, như động cơ đốt nhiên liệu.

**Vì sao nghe có lí.** Dung môi đầy thì không nhận thêm gì. Trông nó như đã hết tác dụng.

**Sai ở đâu.** Nó đầy chứ không hỏng. Tháp thứ hai làm nó rỗng, và nó quay về (@sec:abx-give-back, @fig:abx-amine-loop). Nhà máy chỉ mua dung môi mới để bù phần rò rỉ, phần bay đi và phần hỏng dần.

**Một phép thử.** Hoá đơn sẽ là bao nhiêu, nếu mỗi kilôgam chỉ chạy một vòng? Hãy làm @exr:abx-leaky-loop.
:::

::: misconception mis:abx-cannot-be-washed (Cái gì tan kém thì không rửa ra được)
**Quan niệm.** Nước hầu như không giữ được carbon dioxide, nên rửa bằng nước là vô ích.

**Vì sao nghe có lí.** Một con số nhỏ trông như một chữ không.

**Sai ở đâu.** $K$ lớn thì đòi nhiều nước, chứ không đòi phép màu. Áp suất gấp mười làm $K$ nhỏ đi mười lần (@ex:abx-biogas), và một dung môi biết phản ứng thì thay đổi nó hẳn. Điều bạn không làm được là dùng *ít hơn* lượng ít nhất (@sec:abx-touch).

**Một phép thử.** Hãy tính $\Phi$. Nếu nó lớn hơn 1 thì chỉ cần đủ số bậc.
:::

::: misconception mis:abx-bubbles-are-air (Bọt trong đồ uống là không khí)
**Quan niệm.** Có thứ gì trong suốt và nhẹ nổi lên, vậy nó là không khí.

**Vì sao nghe có lí.** Khi làm nước ấm lên, có những bọt nhỏ hiện ra, và *những bọt ấy* thì phần lớn là không khí.

**Sai ở đâu.** Khí trong đồ uống là khí được ép vào ở nhà máy, và nó là carbon dioxide. Về độ tan thì nó khác hẳn: ở 25 °C và cùng áp suất, nước giữ nó nhiều gấp hai mươi sáu lần so với oxygen, và hơn năm mươi lần so với nitơ (@fig:abx-error-no-air-no-gas).

**Một phép thử.** Hãy so các giá trị trong cột $H$ ở @lab:abx-which-gas. Một thứ đồ uống được nạp không khí ở cùng áp suất thì sẽ nhạt đến đâu?
:::

::: figure fig:abx-error-no-air-no-gas {fig=t2-10-error-no-air-no-gas width=1}
Hai cái chai được nạp ở cùng áp suất và 25 °C, một chai với carbon dioxide và một chai với không khí. Các ô vuông cho thấy khí trong một lít nước của mỗi chai. Tính ra từ các hằng số của @lab:abx-which-gas.
:::
