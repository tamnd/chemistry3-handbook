---
title: Một dòng kết quả
source: content/Q2-computational-chemistry/01-a-question-before-a-calculation/01-one-line-of-output.md
source_hash: "1e015ac4"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta bắt đầu từ chính dòng ấy. Bạn sẽ biết nó đếm cái gì, đếm từ số không nào, và vì sao nó lớn đến thế. Cuối mục này bạn trả lời được câu hỏi đầu tiên của cô bạn, và thấy vì sao cô phải hỏi thêm một câu nữa.

## Con số ấy đếm cái gì {#sec:pln-what-it-counts}

Năng lượng nào cũng được đếm từ một chỗ nào đó. Độ cao của ngọn núi tính từ mặt biển, còn các bảng nhiệt trong Tập P3 thì tính từ các đơn chất. Một chương trình tính phân tử không có mặt biển, cũng không có bảng đơn chất. Nó có hạt nhân và electron, nên nó lấy số không duy nhất mà mọi phân tử đều chung nhau: tất cả tháo rời ra.

::: definition def:pln-total-energy (Năng lượng toàn phần) {lean="none: một định nghĩa bằng lời; toán tử năng lượng có chỗ ở trong Tập Q1"}
*Năng lượng toàn phần* $E$ của một phân tử là năng lượng của mọi electron và mọi hạt nhân của nó, khi các hạt nhân được giữ yên ở những chỗ cho trước. Số không của nó là trạng thái mà mọi electron và mọi hạt nhân ở xa nhau vô cùng và đứng yên.
:::

Với nước, đó là 13 hạt: mười electron, một hạt nhân oxygen và hai proton. Khi ở xa nhau và đứng yên, chúng có năng lượng bằng không. Thả cho chúng rơi vào nhau thì chúng nhả năng lượng ra, nên phân tử nằm rất sâu bên dưới số không. Dấu trừ chỉ nói có thế.

::: figure fig:pln-zero {fig=q2-01-zero-of-the-energy width=1}
Từ chỗ không có gì đến một phân tử, trong hai bước. Bước thứ nhất ghép 13 hạt thành các nguyên tử. Bước thứ hai ghép các nguyên tử thành phân tử, và ở tỉ lệ này bạn gần như không nhìn ra nó.
:::

Đơn vị là hartree, $E_\mathrm{h}$. Một hartree cho mỗi phân tử bằng 2625,5 kJ cho mỗi mol. Vậy số −76,02677 của cô bạn là
$$ E = \qty{-76.02677}{} \times \qty{2625.5}{kJ/mol} = \qty{-199608}{kJ/mol}. $$ {#eq:pln-water-kj}
Hai trăm nghìn kilôjun cho 18 gam nước. Không phản ứng nào bạn biết đến gần được con số này, và chuyện đó có lí do.

## Vì sao nó lớn đến thế {#sec:pln-why-large}

Hãy nhìn lại hai bước của @fig:pln-zero, lần này có số. Tất cả đều do cùng một phương pháp cho ra: Hartree-Fock với bộ hàm lớn cc-pV5Z.

| | $E$ theo $E_\mathrm{h}$ | Phần |
| --- | --- | --- |
| một nguyên tử oxygen | −74,8188 | 98,4 % |
| hai nguyên tử hydrogen | −1,0000 | 1,3 % |
| bước từ ba nguyên tử đến phân tử | −0,2483 | 0,3 % |
| phân tử nước | −76,0670 | 100 % |

Gần như toàn bộ là nguyên tử oxygen. Và phần lớn năng lượng của nguyên tử oxygen thuộc về hai electron sát hạt nhân, mà hai electron này thì có hydrogen bên cạnh hay không cũng vậy. Cả ngành hoá học nằm trong 0,3 phần trăm cuối cùng. Giả sử bạn muốn cân một thuyền trưởng mà chỉ có cái cân dành cho tàu. Bạn cân con tàu lúc có ông trên tàu, cân lại lúc ông đã xuống, rồi lấy hiệu. Từ đây trở đi ta sẽ làm như thế. Năng lượng toàn phần là con tàu.

::: figure fig:pln-depth {fig=q2-01-depth-of-the-well-to-scale width=1}
Ba thanh, thanh sau là một mẩu của thanh trước được phóng to. Toàn bộ năng lượng của một phân tử nước, phần mà ba nguyên tử nhả ra khi ghép lại, và khoảng chênh 4 kJ/mol giữa hai hình dạng.
:::

::: example ex:pln-how-large (4 kJ/mol lớn cỡ nào?)
*Hai hình dạng của một phân tử chênh nhau 4 kJ/mol. Đó là bao nhiêu phần năng lượng toàn phần của nước? Và cần bao nhiêu chữ số thập phân của hartree để nhìn thấy nó?*

*Đổi ra hartree.* Chia cho 2625,5:
$$ \frac{\qty{4}{kJ/mol}}{\qty{2625.5}{kJ/mol}} = \qty{0.00152}{}. $$
Vậy 4 kJ/mol là 0,0015 $E_\mathrm{h}$. Bạn thấy nó ở chữ số thập phân thứ ba.

*Tính theo phần.* Chia cho năng lượng toàn phần trong @eq:pln-water-kj:
$$ \frac{\qty{4}{kJ/mol}}{\qty{199608}{kJ/mol}} = \qty{2.0e-5}{}. $$
Đó là hai phần của 100 000, nên đáp án cho câu hỏi ở đầu chương là C.

*Chữ số cuối cùng.* Chữ số thập phân thứ năm, 0,00001 $E_\mathrm{h}$, đáng giá 0,026 kJ/mol. Giữ năm chữ số thì bạn không mất gì mà nhà hoá học đo được. Giữ hai chữ số thì bạn mất đến 13 kJ/mol, lớn hơn phần lớn các khoảng chênh giữa những hình dạng.

*Một hình ảnh để nhớ.* Nếu 4 kJ/mol là ông thuyền trưởng nặng 70 kg thì năng lượng toàn phần là con tàu nặng 3500 tấn.
:::

::: figure fig:pln-zoom {fig=q2-01-zoom-into-the-total width=1 interactive=zoom-into-the-total}
Đường đi từ năng lượng toàn phần đến một câu hỏi hoá học, mỗi bước nhỏ đi mười lần. Trên màn hình, bạn xuống từng bước và thấy ở mỗi bước những thứ nào có cỡ ấy.
:::

@fig:pln-zoom đi xuống từ năng lượng toàn phần đến cỡ của một câu hỏi, mỗi bước mười lần. Độ bền của cả hai liên kết nằm ở bước thứ ba. Các khoảng chênh giữa những hình dạng thì đến bước thứ năm và thứ sáu mới hiện ra.

## Đúng đến chữ số cuối cùng, nhưng đúng về cái gì? {#sec:pln-same-digits}

Con số của cô bạn có đúng không? Câu hỏi ấy hợp lí, và nó có câu trả lời rõ ràng. Một nhóm ở Virginia dạy sinh viên tự viết chương trình, và đưa lên mạng những con số để thử. Một trong số đó là phân tử nước ở một hình dạng cho trước, tính bằng phương pháp Hartree-Fock với bộ hàm nhỏ STO-3G [@crawfordh2o2026]. Chúng tôi gõ đúng hình dạng ấy vào một chương trình khác, PySCF [@sun2026].

| Chương trình | Bộ hàm | $E$ theo $E_\mathrm{h}$ |
| --- | --- | --- |
| dự án ở Virginia | STO-3G | −74,942079928192 |
| của chúng tôi, PySCF 2.15.1 | STO-3G | −74,942079928192 |

Mười hai chữ số thập phân, và tất cả đều bằng nhau. Hai nhóm người khác nhau đã viết hai chương trình này. Nếu một bên tính sai một tích phân, bạn sẽ thấy ngay. Sự trùng khớp như vậy nói rằng *phần tính toán* đúng.

Bây giờ hãy để nguyên chương trình và đổi bộ hàm. Hình dạng trong bảng sau hơi khác một chút, và cả ba dòng dùng chung một hình dạng.

| Bộ hàm | Số hàm | $E$ theo $E_\mathrm{h}$ | Moment lưỡng cực theo D |
| --- | --- | --- | --- |
| STO-3G | 7 | −74,96303 | 1,73 |
| cc-pVDZ | 24 | −76,02677 | 2,06 |
| cc-pV5Z | 201 | −76,06705 | 2,00 |

Dòng thứ hai là con số của cô bạn. Vậy là bạn biết cô đã làm gì: Hartree-Fock, một phân tử, bộ hàm cc-pVDZ. Hai chương trình khớp nhau đến mười hai chữ số thập phân, còn hai bộ hàm thì đã khác nhau ngay trước dấu phẩy (@fig:pln-same-digits). Cả hai điều cùng đúng một lúc, vì chúng nói về hai thứ khác nhau. Điều thứ nhất nói về chương trình, điều thứ hai nói về mô hình mà bạn đưa cho chương trình.

::: figure fig:pln-same-digits {fig=q2-01-same-digits-two-programs width=1}
Bên trái, một mô hình trong hai chương trình. Mọi chữ số đều khớp. Bên phải, một chương trình và ba bộ hàm. Các con số chia tay nhau ngay trước dấu phẩy.
:::

Còn chính phân tử thì sao? Bạn có thể ước lượng năng lượng toàn phần thật của nó từ các phép đo. Năng lượng của một nguyên tử là cái giá để lấy hết electron của nó đi, từng cái một. Với ba nguyên tử này, các giá đo được cộng lại thành 76,109 $E_\mathrm{h}$ [@kramida2024]. Tháo nước ra thành các nguyên tử tốn thêm 927 kJ/mol, tức 0,35 $E_\mathrm{h}$ (Tập P2, Chương 3). Vậy nước nằm gần −76,5 $E_\mathrm{h}$, và *mọi* con số trong các bảng của ta đều cao hơn ít nhất 0,4 $E_\mathrm{h}$. Đó là hơn 1000 kJ/mol, lớn hơn độ bền của cả hai liên kết trong phân tử cộng lại.

Bạn có dùng một phương pháp sai nhiều hơn cả phân tử không? Người ta làm thế hằng ngày, và nhận được câu trả lời tốt. Mục sau nói vì sao.

::: check chk:pln-total
1. Đâu là số không của năng lượng toàn phần: các đơn chất hydrogen và oxygen ở 25 °C, ba nguyên tử tự do, hay ba hạt nhân và mười electron ở xa nhau?
2. Một chương trình in ra −0,4999 $E_\mathrm{h}$ cho một nguyên tử hydrogen. Hãy đổi ra kJ/mol. Trả đủ chừng ấy năng lượng thì bạn mua được gì?
3. Hai chương trình cho −76,02677 và −76,02677 với cùng một đầu vào. Một người bạn nói: "Vậy đây là năng lượng tốt cho nước." Bạn trả lời sao?
4. Có người đưa ra một năng lượng với hai chữ số thập phân, −76,03 $E_\mathrm{h}$. Phần bị cắt bỏ nhiều nhất là bao nhiêu kJ/mol?
:::
