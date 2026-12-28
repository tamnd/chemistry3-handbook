---
title: Chỉ các ngọn đèo quyết định
source: content/O3-physical-organic-chemistry/09-the-curtin-hammett-principle/02-only-the-passes-count.md
source_hash: 7aabd737
translator: agent:vi-2026-12
reviewed_by: ""
---

Phần nhân với tốc độ là một quy tắc tốt, nhưng nó cần ba con số: một tỉ số của các phần và hai hằng số tốc độ. Bây giờ có một điều hay xảy ra. Khi viết dưới dạng năng lượng, các con số ấy gộp lại với nhau, và chỉ còn một.

## Chỉ còn một mũi tên {#sec:cuh-one-arrow}

::: figure fig:cuh-two-hills-one-fast-valley {fig=o3-09-two-hills-one-fast-valley width=1 interactive=two-hills-two-valleys}
Hai hình dạng, một ngọn đồi thấp ở giữa, và hai ngọn đèo cao dẫn đến các sản phẩm. Chỉ mũi tên giữa hai đỉnh quyết định tỉ số. Mô hình. Trên trang web, bạn dời cả hai thung lũng và cả hai ngọn đèo, rồi đọc các phần và các sản phẩm.
:::

::: derivation der:cuh-principle (Từ phần và tốc độ đến một khoảng chênh) {lean="none: nhân ba hàm mũ, mọi bước đều có trên trang"}
*Một.* Cánh cửa nhanh, nên các hình dạng cân bằng với nhau: $[\mathrm{B}] = K\,[\mathrm{A}]$. Nếu B nằm cao hơn A một khoảng $\Delta G^\circ$ thì $K = \mathrm{e}^{-\Delta G^\circ/(RT)}$.

*Hai.* Mỗi sản phẩm lớn lên qua lối ra của riêng nó, nên
$$ \frac{\text{tốc độ tạo } \mathrm{P_B}}{\text{tốc độ tạo } \mathrm{P_A}} = \frac{k_\mathrm{B}[\mathrm{B}]}{k_\mathrm{A}[\mathrm{A}]} = K\,\frac{k_\mathrm{B}}{k_\mathrm{A}}. $$ {#eq:cuh-share-times-speed}

*Ba.* Ở vế phải không có gì thay đổi theo thời gian. Nếu hai tốc độ lúc nào cũng có cùng một tỉ số thì hai lượng cũng có tỉ số ấy.

*Bốn.* Mỗi hằng số có chặng leo riêng, tính từ thung lũng của nó: $\Delta G^\ddagger_\mathrm{A}$ từ A, và $\Delta G^\ddagger_\mathrm{B}$ từ B. Phương trình Eyring cho $k_\mathrm{B}/k_\mathrm{A} = \mathrm{e}^{-(\Delta G^\ddagger_\mathrm{B} - \Delta G^\ddagger_\mathrm{A})/(RT)}$, vì $kT/h$ triệt tiêu.

*Năm.* Nhân với $K$. Bây giờ trên số mũ có $\Delta G^\circ + \Delta G^\ddagger_\mathrm{B} - \Delta G^\ddagger_\mathrm{A}$. Hãy đọc nó trên hình vẽ. Xuất phát ở thung lũng A. Đi lên thung lũng B, rồi từ đó leo lên đèo B. Bạn đang đứng trên đỉnh đèo B. Bây giờ trừ đi chặng leo từ A lên đèo A. Còn lại là độ cao của đèo B so với đèo A. Các thung lũng đã biến mất.
:::

::: definition def:cuh-principle (Nguyên lí Curtin-Hammett) {lean="none: một định nghĩa, không có gì để chứng minh"}
Hai hình dạng đổi qua lại nhanh, và mỗi hình dạng làm ra sản phẩm của riêng nó, chậm và không quay lại. Khi ấy tỉ số của các sản phẩm chỉ phụ thuộc vào hiệu năng lượng Gibbs giữa hai [[transition-state|trạng thái chuyển tiếp]]. Đó là [[curtin-hammett-principle|nguyên lí Curtin-Hammett]].
:::

::: law law:cuh-principle (Hai ngọn đèo cho tỉ số) {lean="none: suy ra ở der:cuh-principle, một phát biểu về các tốc độ"}
Giả sử hai hình dạng đổi qua lại nhanh hơn nhiều so với lúc chúng phản ứng, và không sản phẩm nào quay trở lại. Gọi $\Delta\Delta G^\ddagger$ là năng lượng Gibbs của ngọn đèo dẫn đến P~B~ trừ đi năng lượng Gibbs của ngọn đèo dẫn đến P~A~, cả hai tính từ *cùng một* mốc 0. Khi ấy
$$ \frac{[\mathrm{P_B}]}{[\mathrm{P_A}]} = K\,\frac{k_\mathrm{B}}{k_\mathrm{A}} = \mathrm{e}^{-\Delta\Delta G^\ddagger/(RT)}. $$ {#eq:cuh-principle}
:::

Nguyên lí mang tên David Curtin và Louis Hammett [@wikipediacurtinhammett2026]. Đây chính là Hammett của Chương 4 và của Chương 7, và ở đây ông có một ý tưởng thứ ba.

::: example ex:cuh-ten-to-one (Mười trên một)
*Đèo B thấp hơn đèo A 5,7 kJ/mol. Tỉ số các sản phẩm ở 298,15 K là bao nhiêu?*

*Lời giải.* $\Delta\Delta G^\ddagger = -5{,}7$ kJ/mol, nên
$$ \frac{[\mathrm{P_B}]}{[\mathrm{P_A}]} = \mathrm{e}^{\qty{5.7}{}/\qty{2.479}{}} = \qty{10.0}{}. $$

*Nhìn lại.* Chúng ta không hỏi đến phần của các hình dạng. Nếu bạn thấy thiếu chúng, hãy đọc lại định luật. Các phần nằm trong $K$, và các tốc độ nằm trong $k_\mathrm{B}/k_\mathrm{A}$. Hai thứ cùng nhau cho 10, dù mỗi thứ là bao nhiêu.
:::

::: figure fig:cuh-valley-moves {fig=o3-09-valley-moves-nothing-changes width=1}
Mô hình. Ba phân tử có cùng hai ngọn đèo. Thung lũng B nằm cao hơn thung lũng A 0, 4 và 12 kJ/mol. Các phần đi từ 1 : 1 đến 127 : 1, còn tỉ số các sản phẩm lần nào cũng là 1 : 10.
:::

@fig:cuh-valley-moves có thể làm bạn thấy như một trò ảo thuật. Ở hình thứ ba, B hiếm đến mức trong một trăm phân tử có thể không có phân tử nào ở dạng ấy. Vậy mà mười trong mười một phân tử sản phẩm vẫn đến từ B. Điều gì đã thay đổi để chuyện này xảy ra được? *Chặng leo*. Thung lũng B càng cao thì đường từ đó lên đỉnh càng ngắn, và $k_\mathrm{B}$ càng lớn. Hình dạng hiếm vừa hiếm vừa nhanh *vì cùng một lí do*: nó đứng cao.

## Hai câu có vẻ cãi nhau {#sec:cuh-two-sentences}

"Phần của các hình dạng không có vai trò gì." "Tỉ số là phần nhân với tốc độ." Câu nào đúng? Cả hai, và chỗ khác nhau là bạn đang cầm trong tay thứ gì.

- Bạn biết hai *ngọn đèo*, tính từ cùng một mốc 0. Khi ấy bạn không cần các phần.
- Bạn biết hai *hằng số tốc độ*, mỗi hằng số tính từ hình dạng của nó. Khi ấy bạn cần thêm các phần, vì mỗi hằng số được đo từ thung lũng riêng.

Lỗi sai là trộn hai thứ ấy. Có người lấy hiệu của hai chặng leo, quên rằng chúng bắt đầu ở hai độ cao khác nhau, rồi đặt nó vào @eq:cuh-principle. Bài viết tổng quát cảnh báo về lỗi này, và về câu "các phần không bao giờ có vai trò" [@wikipediacurtinhammett2026].

::: pitfall pit:cuh-two-zeros (Hai chặng leo từ hai thung lũng)
$\Delta G^\ddagger_\mathrm{B} - \Delta G^\ddagger_\mathrm{A}$ không phải là $\Delta\Delta G^\ddagger$ của chương này, trừ khi hai thung lũng cao bằng nhau. Hãy lấy trang mở đầu. Hai hình dạng chênh nhau $2{,}479 \times \ln 199 = 13{,}1$ kJ/mol, và hai tốc độ chênh nhau $2{,}479 \times \ln 3781 = 20{,}4$ kJ/mol. Khoảng chênh giữa hai đỉnh là $20{,}4 - 13{,}1 = 7{,}3$ kJ/mol, tức là 95 trên 5. Hãy vẽ cả hai thung lũng và cả hai đỉnh trước khi bạn trừ.
:::

Các phần còn có vai trò ở một chỗ nữa: ở *tốc độ* chung. Một thung lũng A sâu làm chặng leo dài hơn cho mọi phân tử, cả cho những phân tử đi qua B. Vì thế, một thay đổi chỉ hạ thung lũng xuống sẽ làm phản ứng chậm đi mà không đụng đến tỉ số. Chúng ta trở lại chuyện này ở @sec:cuh-trap.

## Một cái thước cho khoảng chênh {#sec:cuh-ruler}

::: figure fig:cuh-ratio-against-gap {fig=o3-09-ratio-against-gap width=1}
Tỉ số các sản phẩm theo khoảng chênh giữa hai ngọn đèo ở 25 °C, trên thang luỹ thừa của mười. Tính ra.
:::

| Khoảng chênh, kJ/mol | 1 | 2 | 4 | 5,7 | 7,3 | 11,4 | 17,1 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Tỉ số | 1,5 : 1 | 2,2 : 1 | 5,0 : 1 | 10 : 1 | 95 : 5 | 99 : 1 | 999 : 1 |

Hãy nhớ một con số: *5,7 kJ/mol là một thừa số mười ở nhiệt độ phòng.* Gấp đôi thành một trăm, gấp ba thành một nghìn. Bản thân các ngọn đồi cao 80 hoặc 100 kJ/mol. Vậy một chênh lệch vài phần trăm giữa hai ngọn đồi quyết định trong bình có gì.

::: example ex:cuh-error-of-a-kilojoule (1 kJ/mol đáng giá bao nhiêu?)
*Một chương trình máy tính tìm ra hai ngọn đèo cao 100,0 và 95,7 kJ/mol. Hiệu của chúng có thể sai 1 kJ/mol. Bạn được nói gì về tỉ số?*

*Lời giải.* Khoảng chênh là 4,3 kJ/mol, và tỉ số là $\mathrm{e}^{4{,}3/2{,}479} = 5{,}7$. Sai số 1 kJ/mol là một thừa số $\mathrm{e}^{1/2{,}479} = 1{,}50$, lên hoặc xuống. Vậy tỉ số nằm giữa 3,8 và 8,5.

*Nhìn lại.* "Sản phẩm phụ chiếm từ 11 đến 21 %" là một câu trung thực. "Chương trình của chúng tôi dự đoán 5,7 trên 1" thì không. 1 kJ/mol là 1 % của ngọn đồi, và nó làm kết quả thay đổi đến một nửa.
:::

Còn nhiệt độ thì sao? Nếu khoảng chênh giữ nguyên, tỉ số lớn lên khi trời lạnh, vì $RT$ nhỏ đi (@fig:cuh-ratio-with-temperature). Khoảng chênh 5,7 kJ/mol cho 6 trên 1 ở 100 °C, 10 trên 1 ở 25 °C và 34 trên 1 ở −78 °C. Đó là một lí do khiến các nhà hoá học làm lạnh một phản ứng phải lựa chọn. Nhưng khoảng chênh không nhất thiết phải giữ nguyên. Nó có một phần đến từ entropy, và @exr:cuh-colder cho thấy một trường hợp mà làm lạnh lại khiến mọi thứ tệ hơn. Và khi lạnh, cánh cửa cũng chậm đi.

::: figure fig:cuh-ratio-with-temperature {fig=o3-09-ratio-with-temperature width=1}
Cùng một khoảng chênh 5,7 kJ/mol ở năm nhiệt độ. Tính ra, với một khoảng chênh không thay đổi theo nhiệt độ.
:::

## Một amine có hai hình dạng {#sec:cuh-amine}

Bây giờ là một phân tử thật. *N*-methylpiperidine là một vòng sáu cạnh như cyclohexane, có một nguyên tử nitrogen ở một đỉnh và một nhóm methyl trên đó. Nó là một chất lỏng rất dễ cháy, gây bỏng da và mắt [@pubchemmethylpiperidine2026]. Chúng ta chỉ cần nó trên giấy. Nhóm methyl có thể chĩa ra ngoài vòng (vị trí biên) hoặc dựng đứng (vị trí trục). Cặp electron riêng chiếm chỗ còn lại (@fig:cuh-amine-two-shapes).

::: figure fig:cuh-amine-flips {fig=o3-09-amine-flips-and-reacts width=1}
Hai hình dạng và hai sản phẩm của chúng. Một chất Z đến chỗ cặp electron riêng. Z nằm ở đâu cho bạn biết hình dạng nào đã phản ứng.
:::

::: figure fig:cuh-amine-two-shapes {fig=o3-09-amine-two-shapes width=1 interactive=amine-two-shapes-turn}
Chính hai hình dạng ấy bằng quả cầu và que. Bên trái, nhóm methyl chĩa ra ngoài. Bên phải, nó dựng đứng, ở gần hai nguyên tử hydrogen của vòng. Trên trang web, bạn xoay được chúng. Do một chương trình dựng, với các góc của tứ diện và các độ dài làm tròn.
:::

::: example ex:cuh-methylpiperidine (Dạng phổ biến thắng, nhưng không phải nhờ phần của nó)
*Hình dạng dựng đứng nằm cao hơn hình dạng chĩa ra ngoài 3,16 kcal/mol, tức là 13,2 kJ/mol. Trong một phản ứng ở nguyên tử nitrogen, các sản phẩm là 95 trên 5, và phần lớn hơn đến từ hình dạng chĩa ra ngoài [@wikipediacurtinhammett2026]. Các con số này nói gì?*

*Lời giải.* Các phần: $\mathrm{e}^{13{,}2/2{,}479}$, khoảng 207 trên 1. Các sản phẩm: 95 trên 5, tức là 19 trên 1. Vậy khoảng chênh giữa hai ngọn đèo là $2{,}479 \times \ln 19 = 7{,}3$ kJ/mol. Nó nhỏ hơn khoảng chênh giữa hai thung lũng.

Hình dạng hiếm có phần 1 trong 208, và nó làm ra 1 trong 20 phần sản phẩm. Vậy mỗi phân tử ở hình dạng hiếm đi ra nhanh gấp $207/19 = 11$ lần một phân tử ở hình dạng phổ biến.

*Nhìn lại.* Ở đây hình dạng phổ biến đúng là cho sản phẩm chính. Một người bạn đếm đầu người sẽ đoán đúng ai thắng. Nhưng bạn ấy dự đoán 207 trên 1, và sai mười một lần. *Đoán đúng người thắng không phải là bằng chứng cho một lí do đúng.*
:::

Cửa có rộng không? Nguyên tử nitrogen lộn ngược như một chiếc ô gặp gió. Một bảng các ngọn đồi đo được và tính ra ghi 8,7 kcal/mol cho sự lộn này, tức là 36 kJ/mol [@stylianakis2023]. Với phương trình Eyring, từ hình dạng phổ biến có khoảng 2,6 triệu lần lộn mỗi giây, nếu chúng ta đặt nhiệt đo được của sự lộn vào chỗ năng lượng Gibbs của nó. Một phản ứng mất nhiều phút không có cách nào làm xáo trộn cân bằng này.

::: check chk:only-the-passes-count
1. Một phản ứng ở 25 °C cho 80 % P~A~ và 20 % P~B~. Khoảng chênh giữa hai ngọn đèo lớn bao nhiêu, và ngọn đèo nào cao hơn?
2. @fig:cuh-check-which-arrow có bốn mũi tên. Bạn cần mũi tên nào cho tỉ số các sản phẩm? Ba mũi tên nào cùng nhau cũng làm được việc ấy? Mũi tên nào cho bạn biết các phần?
3. Một dung môi mới làm thung lũng A sâu thêm 3 kJ/mol và để hai ngọn đèo cùng thung lũng B ở chỗ cũ. Tỉ số, các phần và tốc độ thay đổi ra sao?
4. Hai hình dạng có phần bằng nhau. Tỉ số các sản phẩm có bắt buộc phải là 1 trên 1 không?
:::

::: figure fig:cuh-check-which-arrow {fig=o3-09-check-which-arrow-counts width=1}
Dành cho câu tự kiểm tra 2. Hai thung lũng, hai ngọn đèo, và bốn mũi tên đánh số từ 1 đến 4.
:::
