---
title: Phần triệu
source: content/E4-geochemistry/05-trace-elements/01-parts-per-million.md
source_hash: ca5247c1
translator: agent:vi-2026-12
reviewed_by: ""
---

Lấy một gam basalt ở đầu chương. Đó là một vụn đen, to bằng hạt đậu. Trong đó có bao nhiêu nguyên tử cerium, và nguyên tử này cách nguyên tử kia bao xa?

## Nguyên tố chính, nguyên tố phụ và nguyên tố vết {#sec:ppm-main-minor-trace}

Tám nguyên tố làm nên 99 phần trăm lớp vỏ. Chúng dựng nên các khoáng vật, và bớt đi một trong số đó là bạn có một loại đá khác. Dưới chúng là vài nguyên tố có vài phần mười phần trăm, như titanium. Đó là các nguyên tố *phụ*. Tất cả những nguyên tố còn lại gộp chung chưa đầy một phần trăm, mà đó là phần lớn bảng tuần hoàn.

::: figure fig:ppm-main-minor-trace {fig=e4-05-main-minor-trace width=1}
Mười chín nguyên tố của lớp vỏ trên một trục luỹ thừa của mười. Từ oxygen đến vàng là một trăm triệu lần. Dữ liệu của Taylor, theo [@parker1967].
:::

Bây giờ hãy đếm. Một gam basalt này có 22,6 µg cerium. Với 140,1 g/mol, đó là $1{,}6\times10^{-7}$ mol. Cả gam đá có khoảng 0,046 mol nguyên tử đủ loại, vì nguyên tử của basalt trung bình nặng khoảng 22 g/mol.

::: example ex:ppm-one-in-many (Một nguyên tử cerium cô đơn đến đâu?)
*Câu hỏi.* Trong bao nhiêu nguyên tử của basalt thì có một nguyên tử cerium?

*Tính.*
$$ \frac{\qty{0.0457}{}}{\qty{1.61e-7}{}} = \qty{2.8e5}{} . $$
Vậy cứ khoảng 280 000 nguyên tử mới có một là cerium. Hãy xếp chừng ấy nguyên tử thành một khối lập phương. Mỗi cạnh có 66 nguyên tử, vì $66^3 = 287\,000$.

*Kiểm tra.* Theo khối lượng, cerium là một phần trong 44 000. Nguyên tử cerium nặng gấp 6,4 lần nguyên tử trung bình, vậy tính theo số nguyên tử thì nó phải hiếm hơn 6,4 lần nữa: $44\,000\times6{,}4 = 282\,000$. Khớp.

*Điều này có nghĩa gì?* Từ nguyên tử cerium này đến nguyên tử cerium kế tiếp có chừng 66 nguyên tử khác xếp hàng. Chúng không hề biết đến nhau.
:::

Nhờ cô đơn như thế mà nguyên tố vết dễ tính. Một nguyên tố chính lấp đầy các chỗ của tinh thể và làm tinh thể thay đổi. Olivine có thêm sắt thì tinh thể đổi kích thước và đổi cả nhiệt độ nóng chảy. Còn quanh một nguyên tử vết chỉ toàn người lạ. Nếu bạn tăng lượng của nó lên gấp đôi thì số khách đi tìm chỗ cũng gấp đôi, và mỗi vị khách vẫn gặp đúng tinh thể như trước. Vậy số khách ngồi vào cũng gấp đôi. *Tỉ số* giữa tinh thể và khối nóng chảy vẫn như cũ (@def:mvl-partition-coefficient).

::: definition def:ppm-trace-element (Nguyên tố vết) {concept=trace-element lean="none: một định nghĩa, không có gì để chứng minh"}
**Nguyên tố vết** của một loại đá là nguyên tố có ít đến mức không dựng nổi khoáng vật riêng và không làm thay đổi cách đá nóng chảy. Nó làm khách trong khoáng vật của các nguyên tố khác, hoặc ở lại trong khối nóng chảy. Tỉ số giữa hai bên không phụ thuộc vào việc có bao nhiêu nguyên tố ấy. Trong phần lớn các loại đá, điều này đúng khi hàm lượng dưới khoảng 1000 ppm.
:::

Câu cuối chỉ là quy tắc áng chừng, còn câu đầu mới quyết định. Zirconium với 200 ppm trong đá granite thường dựng những tinh thể zircon nhỏ, khoáng vật của riêng nó. Khi ấy nó không phải nguyên tố vết theo nghĩa của ta, dù con số nhỏ. Kali thì có thể là cả hai. Trong đá có feldspar kali, nó dựng nên khoáng vật. Trong đá gồm olivine và pyroxene, nó chỉ là khách với vài trăm ppm.

::: figure fig:ppm-check-trace {fig=e4-05-check-is-it-a-trace width=1}
Bốn nguyên tố trong bốn loại đá. Theo @def:ppm-trace-element, nguyên tố nào là nguyên tố vết? Các loại đá này là tự nghĩ ra.
:::

## Ít mà vẫn quan trọng {#sec:ppm-little-and-important}

::: misconception mis:ppm-too-little-to-matter (Vài ppm thì có nghĩa lí gì)
*"Chỉ có 20 ppm thôi, bỏ qua đi."* Với trọng lượng hòn đá thì đúng. Với *lịch sử* của nó thì sai. Hai khối nóng chảy có thể có các nguyên tố chính giống nhau đến chữ số thứ hai, trong khi một nguyên tố vết chênh nhau mười lần. @sec:ppm-little-and-important so sánh hai khối như thế, và @fig:ppm-dye vẽ chúng. Gặp một con số nhỏ, hãy hỏi: nhỏ *so với cái gì*? Nguyên tố vết lên tiếng qua tỉ số của nó với lúc ban đầu, không phải qua lượng của nó.
:::

::: figure fig:ppm-dye {fig=e4-05-a-dye-in-the-melt width=1}
Hai khối nóng chảy tự nghĩ ra, từ cùng một loại đá. Các nguyên tố chính gần bằng nhau. Một nguyên tố vết không vào tinh thể có 5 ppm ở khối này và 50 ở khối kia. Trong mô hình này, khối thứ nhất là một phần mười của đá, khối thứ hai là một phần trăm.
:::

Bạn đã gặp điều này ở một chuyện khác. Lượng phẩm đỏ trong bồn tắm chẳng cân nào cân nổi, thế mà nếu lần nào cũng nhỏ một giọt như nhau thì ai cũng thấy ngay bồn đầy hay vơi một nửa. Màu đậm nói "ít nước". Cũng vậy, một nguyên tố vết nhiều lên nói "ít đá nóng chảy". Hai mục sau biến câu ấy thành công thức.

Đá thật cũng cho thấy điều này. Con tàu còn lấy lên một mẩu basalt khác, 556-2-1, từ một lỗ khoan khác. Nó có 6,1 ppm cerium, còn 558-29-1 có 22,6 [@hertogen1985]. Cả hai đều đen, cả hai đều là basalt, và chúng chênh nhau 3,7 lần. Bạn sẽ cần cả hai ở @sec:ppm-one-that-fits.

::: check chk:ppm-parts-per-million
1. Điền cột cuối của @fig:ppm-check-trace, và nêu lí do bằng ba từ.
2. Một hòn đá có 50 ppm một nguyên tố vết. Trong một kilôgam có bao nhiêu miligam, và trong một tấn có bao nhiêu gam?
3. Có người tăng lượng một nguyên tố vết trong đá lên gấp đôi rồi làm đá nóng chảy như trước. Hàm lượng trong khối nóng chảy, hàm lượng trong tinh thể và tỉ số giữa chúng thay đổi thế nào?
4. Vì sao câu ấy không thể đúng cho silicon?
:::
