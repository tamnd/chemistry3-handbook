---
title: Một đơn vị cho nguyên tử
source: content/S13-atoms-and-the-periodic-table/04-atoms-on-a-scale/01-a-unit-for-atoms.md
source_hash: 7c9391e8
translator: agent:vi-2026-12
reviewed_by: ""
---

Một nguyên tử vàng có khối lượng bao nhiêu? Tính bằng gam thì đó là con số trong @fig:iso-gram-is-too-large. Bạn hãy thử đọc to nó lên. Hãy thử chép lại nó mà không sai chỗ nào.

::: figure fig:iso-gram-is-too-large {fig=s13-04-gram-is-too-large width=1}
Khối lượng của một nguyên tử vàng tính bằng gam. Sau dấu phẩy là 21 số không.
:::

Con số ấy đúng, mà không ai làm việc được với nó. Lỗi nằm ở đơn vị. Bạn không cân một lá thư bằng tấn, và bạn không đo một cây bút chì bằng kilômét. Nguyên tử cần một đơn vị cỡ của nó.

## Cân nguyên tử bằng nguyên tử {#sec:iso-against-carbon}

Làm sao tìm được một đơn vị tốt? Hãy lấy một nguyên tử rồi so mọi nguyên tử khác với nó. Các nhà hoá học đã thoả thuận chọn nguyên tử carbon-12. Hạt nhân của nó có 6 proton và 6 neutron.

@fig:iso-weigh-against-carbon cho thấy ý ấy bằng một cái cân đĩa. Không có cái cân nào như thế cho từng nguyên tử. Nhưng phép so sánh thì có thật, và @sec:sort-them-in-flight cho thấy người ta làm thế nào.

::: figure fig:iso-weigh-against-carbon {fig=s13-04-weigh-against-carbon width=1}
Một nguyên tử carbon-12 so với một và với ba nguyên tử helium-4. Cái cân chỉ là hình ảnh của phép so sánh.
:::

Một nguyên tử helium thì quá nhẹ. Ba nguyên tử helium và một nguyên tử carbon thì gần như thăng bằng. Vậy một nguyên tử helium có khối lượng bằng khoảng một phần ba nguyên tử carbon.

Bây giờ hãy chia khối lượng của nguyên tử carbon thành mười hai phần bằng nhau. Một phần là đơn vị.

::: definition def:iso-atomic-mass-unit (Đơn vị khối lượng nguyên tử) {lean="none: thoả thuận về một đơn vị"}
Một *[đơn vị khối lượng nguyên tử]{.idx}*, viết là 1 u, là một phần mười hai khối lượng của một nguyên tử carbon-12.
:::

Theo đơn vị này, một nguyên tử carbon-12 có khối lượng đúng 12 u. Đó không phải là kết quả đo. Đó là một thoả thuận, giống như độ dài của mét. Mọi khối lượng khác được đo bằng cách so với nó.

@fig:iso-one-u cho thấy thoả thuận ấy có ích gì. Bây giờ các khối lượng là những con số bạn nói ra được. Hydrogen-1 có 1,008 u, helium-4 có 4,003 u, và vàng-197 có 196,97 u.

::: figure fig:iso-one-u {fig=s13-04-one-u width=1}
Các nguyên tử vẽ thành hàng gạch, mỗi viên gạch là 1 u. Đây là hình ảnh của khối lượng, không phải của hình dạng nguyên tử.
:::

Các con số này gần với các số khối 1, 4 và 197. Điều đó có lí do. Một proton và một neutron đều có khối lượng gần 1 u, còn electron thì gần như không có. Vậy số proton và neutron đếm chung lại gần bằng khối lượng tính theo u.

::: misconception mis:iso-whole-numbers (Khối lượng nguyên tử có phải là số nguyên không?)
*"Vàng-197 có khối lượng 197."* Đó là số khối. Nó là một số đếm, nên nó là số nguyên. Còn khối lượng thì được đo, và nó là 196,967 u. Chỉ với carbon-12 thì hai con số mới bằng nhau hoàn toàn, vì đơn vị được làm ra từ chính nguyên tử này.

Trong một nghiên cứu với hơn 3000 học sinh trung học phổ thông, nhiều câu trả lời sai có cùng một kiểu: khối lượng nguyên tử là số nguyên [@schmidt2003]. Để ước lượng nhanh thì số nguyên là đủ tốt. Khi bạn tính một trung bình thì chỗ chênh lệch nhỏ ấy có ảnh hưởng, như @sec:back-from-the-mean sẽ cho thấy.
:::

## Trở lại với gam {#sec:iso-back-to-the-gram}

1 u là bao nhiêu gam? Người ta đã đo điều này rất cẩn thận [@codata2022]:
$$ \qty{1}{u} = \qty{1.66}{} \times 10^{-27}\ \text{kg} = \qty{1.66}{} \times 10^{-24}\ \text{g}. $$
Với một con số này, bạn đi được từ một nguyên tử đến những vật cầm trong tay.

::: example ex:iso-unit (Trong một đồng xu bằng đồng có bao nhiêu nguyên tử?)
Một đồng xu bằng đồng (copper) nguyên chất có khối lượng 5 g. Khối lượng trung bình của một nguyên tử đồng là 63,546 u. Trong đồng xu có bao nhiêu nguyên tử?

Trước hết hãy viết khối lượng của một nguyên tử bằng gam:
$$ \qty{63.546}{} \times \qty{1.6605}{} \times 10^{-24}\ \text{g} = \qty{1.055}{} \times 10^{-22}\ \text{g}. $$
Rồi xem 5 g gấp bao nhiêu lần nó:
$$ \frac{\qty{5}{g}}{\qty{1.055}{} \times 10^{-22}\ \text{g}} = \qty{4.7}{} \times 10^{22}. $$
Đó là 47 nghìn tỉ tỉ nguyên tử. Giả sử mỗi giây bạn đếm một nguyên tử và không bao giờ ngủ. Bạn cần 1,5 triệu tỉ năm. Tuổi của cả vũ trụ còn ít hơn thế một trăm nghìn lần.
:::

@fig:iso-coin-count cho thấy cũng cách tính ấy bằng hình vẽ. Khi làm một bài như thế, bạn hãy đi theo hình từ trái sang phải.

::: figure fig:iso-coin-count {fig=s13-04-coin-count width=1}
Từ một đồng xu đến một số đếm. Bạn chia khối lượng của tất cả cho khối lượng của một.
:::

"Nặng gấp bao nhiêu lần" là câu hỏi mà đơn vị này trả lời tốt nhất. Một nguyên tử 24 u nặng gấp đôi một nguyên tử 12 u. Ở đây bạn không cần đến gam. @fig:iso-check-how-many-times có bốn cặp như thế cho bạn.

::: figure fig:iso-check-how-many-times {fig=s13-04-check-how-many-times width=1}
Dùng cho các câu hỏi bên dưới. Các con số là số khối, và ở đây như thế là đủ tốt.
:::

::: check chk:a-unit-for-atoms
1. Hãy nhìn @fig:iso-check-how-many-times. Ở mỗi cái cân, cần bao nhiêu nguyên tử nhẹ ở bên phải để cân thăng bằng? Có một trường hợp không số nguyên nào làm được. Đó là trường hợp nào?
2. Vì sao khối lượng của carbon-12 đúng bằng 12 u, còn khối lượng của helium-4 thì không đúng bằng 4 u?
3. Có người nói: "Nguyên tử vàng nặng lắm, nó có 197 gam." Sai ở chỗ nào?
:::
