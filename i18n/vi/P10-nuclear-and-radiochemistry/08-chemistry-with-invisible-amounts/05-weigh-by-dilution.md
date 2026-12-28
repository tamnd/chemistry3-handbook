---
title: Cân bằng cách pha loãng
source: content/P10-nuclear-and-radiochemistry/08-chemistry-with-invisible-amounts/05-weigh-by-dilution.md
source_hash: f24c4d39
translator: agent:vi-2026-12
reviewed_by: ""
---

Cái cân thích có tất cả trên đĩa của nó. Nhưng nhiều khi bạn không thể thu gom tất cả. Phần lớn chất nằm trong lá, trên thuỷ tinh, trong nước rửa. Bạn có thể biết khối lượng của một thứ khi trong tay chỉ có một mẩu vụn của nó không? Có thể, nếu bạn có một phần đã đánh dấu.

## Trong hồ có bao nhiêu con cá? {#sec:inv-lake}

Bạn không thể tát cạn một cái hồ để đếm cá. Vậy bạn bắt 60 con, đánh một dấu nhỏ lên mỗi con, rồi thả chúng ra. Bạn đợi cho đến khi chúng bơi đi khắp nơi. Rồi bạn bắt 40 con, ở đâu cũng được, và nhìn: 8 con trong đó có dấu. Tám trên bốn mươi là một phần năm. Vậy những con có dấu là một phần năm của *toàn bộ* cá, và trong hồ có khoảng $5 \times 60 = 300$ con.

::: figure fig:inv-lake {fig=p10-08-fish-in-a-lake width=1}
Đánh dấu, trộn đều, nhìn một ít. Tỉ lệ cá có dấu trong lưới là tỉ lệ cá có dấu trong hồ. Bạn không bao giờ thấy phần còn lại.
:::

Hãy để ý những gì *không* cần đến. Bạn không cần biết tấm lưới tốt đến đâu. Bạn không cần bắt lại đúng 60 con ấy. Và nếu một nửa mẻ lưới bị tuột mất trên đường vào bờ, câu trả lời không thay đổi, vì chính *tỉ lệ* lên tiếng. Trong bài thực hành của chương này, bạn làm việc đó trên giấy (@lab:inv-fish-and-beans).

## Cũng thế với các nguyên tử {#sec:inv-dilution}

Bây giờ cá là các phân tử của một chất, và dấu là một nguyên tử phóng xạ trong phân tử. Trước thí nghiệm, bạn biết hai điều về phần đã đánh dấu: khối lượng $m_\mathrm{s}$ của nó, và mỗi miligam của nó cho bao nhiêu phân rã mỗi giây. Đại lượng thứ hai này ta viết là $\mathcal{A}_\mathrm{s}$, độ phóng xạ theo khối lượng. Bạn cho phần ấy vào mẫu và trộn cho đến khi giọt nào cũng như giọt nào. Rồi bạn lấy một mẩu sạch của chất, cân nó, và đếm nó. Nó cho $\mathcal{A}_\mathrm{m}$, ít hơn trước, vì chất thường đã làm nó loãng đi.

::: figure fig:inv-dilute {fig=p10-08-dilute-and-count width=1}
Vẫn bức tranh ấy với các phân tử. Phần đã đánh dấu đi vào phần chưa biết, tất cả được trộn đều, rồi một phần nhỏ sạch được cân và đếm.
:::

::: derivation der:inv-dilution (Một khối lượng từ hai độ phóng xạ) {lean="none: một phép cân bằng, giải ra một ẩn"}
Trộn không làm mất dấu nào. Độ phóng xạ trước đó là $m_\mathrm{s} \mathcal{A}_\mathrm{s}$, và nó nằm trong phần đã đánh dấu. Sau khi trộn, vẫn độ phóng xạ ấy trải ra trên khối lượng $m + m_\mathrm{s}$, với $m$ là cái ta đang tìm:
$$ m_\mathrm{s}\, \mathcal{A}_\mathrm{s} = (m + m_\mathrm{s})\, \mathcal{A}_\mathrm{m}. $$
Chia cho $\mathcal{A}_\mathrm{m}$ và chuyển $m_\mathrm{s}$ sang vế kia:
$$ m = m_\mathrm{s} \left( \frac{\mathcal{A}_\mathrm{s}}{\mathcal{A}_\mathrm{m}} - 1 \right). $$ {#eq:inv-dilution}
Chỉ thương của hai độ phóng xạ là đáng kể. Vì vậy máy dò nào cũng được, miễn là cả hai lần nó thấy cùng một phần của các phân rã.
:::

::: example ex:inv-dilution (Ba mươi miligam mà không ai thu gom)
*Câu hỏi.* Người ta thêm vào một mẫu 10 mg chất đã đánh dấu, cho 1000 số đếm mỗi phút với mỗi miligam. Sau khi trộn, một phần sạch cho 250 số đếm mỗi phút với mỗi miligam. Trong mẫu có bao nhiêu chất ấy?

*Hãy đoán trước.* Độ phóng xạ của mỗi miligam đã giảm còn một phần tư. Vậy câu trả lời có phải là 40 mg không?

*Cách làm.* Theo @eq:inv-dilution
$$ m = 10\ \mathrm{mg} \left( \frac{1000}{250} - 1 \right) = 30\ \mathrm{mg}. $$

*Nhìn lại.* Toàn bộ gấp bốn lần phần đã đánh dấu, là 40 mg. Nhưng 10 mg trong 40 mg ấy đến từ chính tay ta. Số trừ một lấy chúng ra lại.
:::

Đây *không phải* là hiệu suất hoá học, tuy nó là họ hàng gần. Trong @ex:inv-with-carrier, ta biết khối lượng và tìm độ phóng xạ. Ở đây ta biết độ phóng xạ và tìm khối lượng.

## Những mất mát không quan trọng {#sec:inv-loss-free}

Giả sử bạn làm đổ một phần ba hỗn hợp. Mẩu mà bạn đếm vẫn giống phần còn lại, nên $\mathcal{A}_\mathrm{m}$ vẫn thế. *Sau khi trộn, bạn muốn làm mất bao nhiêu cũng được.*

::: figure fig:inv-loss {fig=p10-08-loss-does-not-matter width=1}
Khối lượng tìm được theo phần bị mất dọc đường, cho mẫu của @ex:inv-dilution. Các chấm đặc cho biết @eq:inv-dilution cho gì. Các vòng rỗng cho biết người thu gom chất rồi đặt lên cân sẽ thấy gì. Tính cho một mẫu tự nghĩ ra.
:::

Nhưng đằng sau món quà này có ba điều kiện.

- *Phải trộn đều hoàn toàn.* Những con cá có dấu mà cứ ở với nhau trong một cái vịnh thì làm hỏng phép đếm.
- *Dấu phải ở cùng một dạng hoá học.* Nếu trong mẫu, kim loại bị giữ trong một phân tử mà kim loại đã đánh dấu lại tự do, thì hai bên không đi cùng một đường.
- *Phần đã đánh dấu phải vào trước các mất mát.* Cái gì mất trước đó là mất hẳn, và không phương trình nào mang nó trở lại.

Và các dấu không được đi lang thang từ phân tử này sang phân tử khác. Đó là một câu hỏi cho chương sau.

::: check chk:inv-dilution
Trong mỗi hàng của @fig:inv-check-dilution thiếu một con số.

1. Hãy điền bốn chỗ trống.
2. Ở hàng nào thì khó tin được kết quả, dù phép tính đúng? Hãy nghĩ đến những thay đổi nhỏ của số đếm.
:::

::: figure fig:inv-check-dilution {fig=p10-08-check-mass-by-dilution width=1}
Dùng cho @chk:inv-dilution. Bốn mẫu, mỗi mẫu có một chỗ trống. Tự nghĩ ra.
:::

## Dấu không cần phải phân rã {#sec:inv-heavy-water}

Trong một con người có bao nhiêu nước? Không cái cân nào nói được. Vào những năm 1930, George de Hevesy đến với những câu hỏi như vậy nhờ *nước nặng*, trong đó hydrogen (hiđro) có thêm một neutron. Nó không phóng xạ. Một người uống nước có một ít nước nặng, và phần nước nặng trong những gì cơ thể thải ra cho biết một phân tử nước ở lại bao lâu: trung bình 13,5 ngày, có phân tử vài phút và có phân tử vài tháng [@hevesy1944].

Cũng ý ấy dùng được cho lượng nước. Ở hạt Nyeri của Kenya, các nhà nghiên cứu muốn biết cơ thể phụ nữ thay đổi thế nào khi họ dùng một loại hormone tránh thai. Các chị uống một phần nhỏ nước nặng đã đong sẵn. Sau đó, tỉ lệ hydrogen nặng trong nước bọt của họ cho biết phần ấy đã loãng đi đến đâu. Từ đó có lượng nước của cả cơ thể, và từ lượng nước có khối lượng không mỡ và khối lượng mỡ [@langat2025]. Cá là các phân tử nước, cái hồ là một con người, và mẻ lưới là một chút nước bọt.

Trong một máy đo phổ khối lượng, bất cứ nguyên tử nào thuộc loại hiếm hơn cũng có thể làm dấu. Những phép đo lượng nhỏ được tin cậy nhất ngày nay được làm như thế, và Tập A11 sẽ đưa ý này đến tận cùng. Dấu phóng xạ là cái đầu tiên, vì nó đếm được khi không gì khác đếm được.
