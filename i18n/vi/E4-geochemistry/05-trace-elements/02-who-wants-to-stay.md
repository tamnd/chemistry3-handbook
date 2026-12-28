---
title: Ai muốn ở lại?
source: content/E4-geochemistry/05-trace-elements/02-who-wants-to-stay.md
source_hash: 90d6abc7
translator: agent:vi-2026-12
reviewed_by: ""
---

Tinh thể và khối nóng chảy chạm nhau. Một ion đến đường biên và phải chọn. Bên khối nóng chảy, ai cũng có chỗ. Bên tinh thể chỉ có những chỗ ngồi cố định, mỗi chỗ một kích thước và một điện tích. Điều gì quyết định?

## Mỗi khoáng vật một con số {#sec:ppm-one-mineral}

Con số ấy là hệ số phân bố, lấy tinh thể chia cho khối nóng chảy. Trong tập này, kí hiệu của nó là $D$, và khoáng vật đứng bên cạnh làm chỉ số: $D_\mathrm{ol}$ là của olivine. Chữ *muốn* trong tên mục chỉ là cách nói. Ion chẳng muốn gì cả. Khi nó ngồi vào một chỗ sai kích thước trong tinh thể, các liên kết bị kéo giãn hoặc bị ép, và điều đó tốn năng lượng.

Có hai cách đo $D$. Cách thứ nhất là để khối nóng chảy cùng tinh thể của nó trong lò cho đến khi không còn gì thay đổi, làm nguội thật nhanh rồi đo cả hai. Cách thứ hai là lấy một thứ dung nham đã đông cứng quanh những tinh thể đầu tiên của nó. Năm 1976, Joseph Arth gom các cặp như thế cho basalt và những loại đá gần với basalt [@arth1976]. Ta dùng các giá trị trung bình của ông.

| | Olivine | Orthopyroxene | Diopside | Plagioclase | Garnet |
| :--- | ---: | ---: | ---: | ---: | ---: |
| Cerium | 0,0069 | 0,024 | 0,070 | 0,12 | 0,028 |
| Neodymium | 0,0066 | 0,033 | 0,12 | 0,081 | 0,068 |
| Samarium | 0,0066 | 0,054 | 0,18 | 0,067 | 0,29 |
| Europium | 0,0068 | 0,054 | 0,18 | 0,34 | 0,49 |
| Gadolinium | 0,0077 | 0,091 | 0,19 | 0,063 | 0,97 |
| Ytterbium | 0,014 | 0,34 | 0,16 | 0,067 | 11,5 |
| Lutetium | 0,016 | 0,42 | 0,13 | 0,060 | 11,9 |
| Strontium | 0,014 | 0,017 | 0,12 | 1,83 | 0,012 |

Table: Hệ số phân bố, tinh thể chia cho khối nóng chảy, giá trị trung bình theo [@arth1976]. Orthopyroxene là pyroxene không có calcium, diopside là pyroxene có calcium, còn plagioclase là feldspar có calcium và natri.

Hãy đọc bảng theo hàng ngang rồi theo cột dọc. Cột olivine toàn số nhỏ. Chỗ của nó vừa với magnesium, mà mọi vị khách trong bảng này đều lớn hơn nhiều. Strontium có điện tích của calcium và không lớn hơn mấy, nên plagioclase nhận nó: gấp 1,83 lần khối nóng chảy. Và ở cuối cột garnet có hai con số lớn hơn hẳn mọi số khác. Hãy nhớ chúng cho đến @sec:ppm-garnet.

::: figure fig:ppm-crystal-over-melt {fig=e4-05-crystal-over-melt width=1}
Cerium, europium và ytterbium trong bốn khoáng vật. Ô vuông là giá trị trung bình, còn thanh ngang đi từ cặp đo thấp nhất đến cặp đo cao nhất. Dữ liệu theo [@arth1976].
:::

Các thanh trong @fig:ppm-crystal-over-melt rất dài. Với ytterbium trong plagioclase, cặp cao nhất gấp 50 lần cặp thấp nhất. Hệ số này phụ thuộc vào nhiệt độ, vào áp suất, vào thành phần của tinh thể và của khối nóng chảy. Vậy giá trị trung bình chỉ là chỉ dẫn đầu tiên, không phải một hằng số của tự nhiên. Ta sẽ trở lại chuyện này khi đánh giá mô hình của mình (@sec:ppm-what-it-does-not-say).

::: definition def:ppm-incompatible-element (Nguyên tố không tương hợp) {concept=incompatible-element lean="none: một định nghĩa, không có gì để chứng minh"}
**Nguyên tố không tương hợp** là nguyên tố vết mà tinh thể của đá nhận ít hơn khối nóng chảy, tức là $D < 1$. Khi $D$ nhỏ hơn 1 rất nhiều, gần như toàn bộ nguyên tố ấy đi vào phần nóng chảy đầu tiên. Nguyên tố có $D > 1$ gọi là nguyên tố *tương hợp*. Hai chữ này luôn gắn với một nguyên tố *và* một nhóm khoáng vật.
:::

Barium và rubidium không tương hợp với đá của lớp manti, cerium cũng thế. Uranium và thorium cũng vậy: không tinh thể phổ biến nào của lớp manti giữ chúng. Trường hợp ngược lại là nickel. Nó có điện tích của magnesium và kích thước gần bằng, nên olivine sẵn lòng nhận nó.

## Cả một hòn đá {#sec:ppm-whole-rock}

Một hòn đá có nhiều khoáng vật, mỗi khoáng vật một con số. Thế thì cả hòn đá ra sao? Lấy một gam tinh thể, với các phần khối lượng $x_1$, $x_2$, $x_3$. Khoáng vật thứ nhất giữ $x_1 C_1$ nguyên tố vết, với $C_1 = D_1 C$, trong đó $C$ là hàm lượng của khối nóng chảy. Cộng lại:
$$ C_\mathrm{s} = x_1D_1C + x_2D_2C + x_3D_3C . $$
Chia cho $C$. Tỉ số giữa toàn bộ tinh thể và khối nóng chảy là
$$ D = x_1D_1 + x_2D_2 + x_3D_3 . $$ {#eq:ppm-bulk}
Đó là hệ số của *cả hòn đá*. Nó là trung bình của các khoáng vật, mỗi khoáng vật tính theo phần của mình.

::: example ex:ppm-bulk-d (Đá manti của chúng ta)
*Câu hỏi.* Lớp manti trên phần lớn là olivine và pyroxene. Hòn đá mô hình của ta, chính là hòn đá ở @sec:fdr-peridotite, có 57 phần trăm olivine, 28 phần trăm orthopyroxene và 15 phần trăm diopside. $D$ của cerium và của ytterbium bằng bao nhiêu?

*Tính.*
$$ D_\mathrm{Ce} = \qty{0.57}{}\times\qty{0.0069}{} + \qty{0.28}{}\times\qty{0.024}{} + \qty{0.15}{}\times\qty{0.070}{} = \qty{0.021}{} , $$
$$ D_\mathrm{Yb} = \qty{0.57}{}\times\qty{0.014}{} + \qty{0.28}{}\times\qty{0.34}{} + \qty{0.15}{}\times\qty{0.16}{} = \qty{0.127}{} . $$

*Kiểm tra.* Một giá trị trung bình phải nằm giữa số nhỏ nhất và số lớn nhất: 0,021 nằm giữa 0,0069 và 0,070, còn 0,127 nằm giữa 0,014 và 0,34.

*Điều này có nghĩa gì?* Cả hai nguyên tố đều không tương hợp. Nhưng hòn đá giữ ytterbium chặt gấp sáu lần cerium. Toàn bộ bí mật của câu hỏi mở đầu nằm ở chỗ khác nhau ấy.
:::

::: figure fig:ppm-weights {fig=e4-05-weights-of-the-minerals width=1}
Mỗi khoáng vật góp bao nhiêu vào $D$ của ytterbium. Hơn một nửa hòn đá là olivine, thế mà nó chỉ góp 6 phần trăm hệ số. Tính bằng @eq:ppm-bulk.
:::

Hãy nhìn @fig:ppm-weights. Khoáng vật chiếm phần lớn nhất không phải là kẻ quyết định. Ba phần tư của $D$ đến từ orthopyroxene, thứ chỉ chiếm hơn một phần tư hòn đá một chút. Vậy một khoáng vật hiếm có thể làm chủ một nguyên tố vết. Với vài phần trăm garnet, bạn sẽ thấy điều đó ở dạng mạnh nhất.

Cũng từ bảng ấy, ta tính được $D$ của các nguyên tố đất hiếm khác trong hòn đá của mình. Bạn sẽ cần chúng nhiều lần:

| | Ce | Nd | Sm | Eu | Gd | Yb | Lu |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $D$ | 0,021 | 0,031 | 0,046 | 0,046 | 0,058 | 0,127 | 0,146 |

Table: Hệ số của cả hòn đá mô hình với 57 phần trăm olivine, 28 phần trăm orthopyroxene và 15 phần trăm diopside, tính từ [@arth1976].

::: figure fig:ppm-check-stays {fig=e4-05-check-who-stays width=1}
Strontium trong hai loại đá. Nó ở lại hay ra đi? Hãy tính cả hai $D$ bằng bảng ở @sec:ppm-one-mineral.
:::

::: check chk:ppm-who-wants-to-stay
1. Tính hai giá trị còn thiếu trong @fig:ppm-check-stays. Trong loại đá nào strontium là nguyên tố không tương hợp?
2. Trong nhiều bảng, chữ *không tương hợp* đứng cạnh tên một nguyên tố mà không kèm khoáng vật nào. Còn thiếu điều gì?
3. Nêu hai lí do, một về kích thước và một về điện tích, vì sao cerium không tìm được chỗ tốt trong olivine.
4. Một hòn đá có 1 phần trăm một khoáng vật với $D_\mathrm{m} = 20$, còn 99 phần trăm kia có $D_\mathrm{m} = 0{,}01$. $D$ của hòn đá bằng bao nhiêu? Khoáng vật nào quyết định?
:::
